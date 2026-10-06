# ActorEvents_670

24 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_CavernStuffz](#_customevent_cavernstuffz)
- [_customEvent_CavernStuffz2](#_customevent_cavernstuffz2)
- [_customEvent_CavernStuffz3](#_customevent_cavernstuffz3)
- [_customEvent_HoleStuffz](#_customevent_holestuffz)
- [_customEvent_OwlStuffz](#_customevent_owlstuffz)
- [_event_](#_event_)
- [_event_10](#_event_10)
- [_event_11](#_event_11)
- [_event_12](#_event_12)
- [_event_13](#_event_13)
- [_event_4](#_event_4)
- [_event_5](#_event_5)
- [_event_6](#_event_6)
- [_event_8](#_event_8)
- [_event_9](#_event_9)
- [_event_Events](#_event_events)
- [_event_GrimoireVault](#_event_grimoirevault)
- [_event_Hole](#_event_hole)
- [_event_OwlEvent](#_event_owlevent)
- [_event_caverns03](#_event_caverns03)
- [_event_caverns617](#_event_caverns617)
- [_event_monumentgameplay](#_event_monumentgameplay)
- [_event_villagers](#_event_villagers)
- [init](#init)

---

### _customEvent_CavernStuffz

**Tables:** `HolesInfo[21][*]`

```python
if "a" in this._TRIGGEREDtext:
    for n in range(4):
        this._DN1 = 42 + n
        if this._DN1 in (42, 43, 44, 45, 999):
            for index in range(len(this._UIinventory15On[floor(this._DN1)])):
                if this._UIinventory15On[floor(this._DN1)][index] == 1:
                    removeImage(this._UIinventory15[floor(this._DN1)][index])
                    this._UIinventory15On[floor(this._DN1)][index] = 0
            this._UIinventory15[floor(this._DN1)] = []
            this._UIinventory15On[floor(this._DN1)] = []
        elif this._UIinventory15On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory15[floor(this._DN1)])
            this._UIinventory15On[floor(this._DN1)] = 0
    this._GenINFO[52] = 0
    for n in range(len(this._GenINFO[107])):
        removeImage(this._GenINFO[107][n][3])
    this._GenINFO[107] = []
if "c" in this._TRIGGEREDtext:
    removeImage(this._UIinventory15[45][floor(this._GenINFO[53])])
    if save.Holes[9][floor(save.Holes[10][floor(this._GenINFO[53])])] < 0:
        this._UIinventory15[45][floor(this._GenINFO[53])] = addImgInst("HoleWellFill0.png")
    else:
        this._UIinventory15[45][floor(this._GenINFO[53])] = addImgInst("HoleWellFill"
          + round(save.Holes[10][floor(this._GenINFO[53])] + 1)
          + ".png")
    attachImageToActor(this._UIinventory15[45][floor(this._GenINFO[53])], this.actor, round(448
      + 150 * pow(-1, (this._GenINFO[53] + 1) % 2)
      + 70 * floor(this._GenINFO[53] / 2)
      * pow(-1, (this._GenINFO[53] + 1) % 2)), 167, 1)
    GrowImgInstREAL(this._UIinventory15[45][floor(this._GenINFO[53])], 1, 1, 1, "OriginTopCentered")
if "b" in this._TRIGGEREDtext:
    save.MenuType2 = 69
    this._GenINFO[52] = 1
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 0:
        i = cache.DNSM
        if cache.DNSM.HoleozDNb14 is set:
            deletei.HoleozDNb14
        this._GenINFO[53] = -1
        this._GenINFO[67] = -1
        for n in range(10):
            if Holes("BucketsOwned", 0, 0) > n:
                if Holes2("HolezBucketGoldOwned", 0, 0) > n:
                    this._UIinventory15[44].push(addImgInst("HoleWellBucket1.png"))
                else:
                    this._UIinventory15[44].push(addImgInst("HoleWellBucket0.png"))
            else:
                this._UIinventory15[44].push(addImgInst("Blank.png"))
            this._UIinventory15On[44].push(1)
            attachImageToActor(this._UIinventory15[44][n], this.actor, round(448
              + 150 * pow(-1, (n + 1) % 2)
              + 70 * floor(n / 2) * pow(-1, (n + 1) % 2)), 167, 1)
            GrowImgInstREAL(this._UIinventory15[44][n], 1, 1, 1, "OriginTopCentered")
            if Holes("BucketsOwned", 0, 0) > n:
                if save.Holes[9][floor(save.Holes[10][n])] < 0:
                    this._UIinventory15[45].push(addImgInst("HoleWellFill0.png"))
                else:
                    this._UIinventory15[45].push(addImgInst("HoleWellFill"
                      + round(save.Holes[10][n] + 1)
                      + ".png"))
            else:
                this._UIinventory15[45].push(addImgInst("Blank.png"))
            this._UIinventory15On[45].push(1)
            attachImageToActor(this._UIinventory15[45][n], this.actor, round(448
              + 150 * pow(-1, (n + 1) % 2)
              + 70 * floor(n / 2) * pow(-1, (n + 1) % 2)), 167, 1)
            GrowImgInstREAL(this._UIinventory15[45][n], 1, 1, 1, "OriginTopCentered")
        this._UIinventory15[45].push(addImgInst("HoleCaveBG.png"))
        this._UIinventory15On[45].push(1)
        attachImageToActor(this._UIinventory15[45][10], this.actor, 354, 158, 1)
        this._UIinventory15[45].push(addImgInst("HoleWellSel.png"))
        this._UIinventory15On[45].push(1)
        attachImageToActor(this._UIinventory15[45][11], this.actor, 290, 164, 1)
        setOrderForImage(this._UIinventory15[45][11], 0)
        this._UIinventory15[45][11].set_alpha(0)
        GrowImgInstREAL(this._UIinventory15[45][11], 1, 1, 1, "OriginTopCentered")
        i = 0
        while i < 10
            and (this._DRI = n = i++, save.Holes[9][floor(max(0, round(this._DRI + -1)))] >= 0):
            this._DN1 = min(20, save.Holes[8][floor(max(0, this._DRI))] + 6)
            this._DN2 = 0
            for index2 in range(floor(this._DN1)):
                this._UIinventory15[42].push(addImgInst("HoleWellBar"
                  + max(0, min(5, floor((save.Holes[8][floor(max(0, this._DRI))] + 5 + (0 - index2)) / 20)))
                  + ".png"))
                this._UIinventory15On[42].push(1)
                attachImageToActor(this._UIinventory15[42][round(len(this._UIinventory15[42])
                  - 1)], this.actor, round(361
                  - 18 * round(this._DN1 - 6)
                  + 42 * index2), round(150
                  + -16 * this._DRI), 1)
            if save.Holes[9][floor(this._DRI)] >= 0:
                this._UIinventory15[44].push(new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("HoleWellSedi" + round(this._DRI + 1) + ".png"), 0, 0, round(42 * this._DN1), 10))))
                this._DN2 = round(42 * this._DN1)
            else:
                this._UIinventory15[44].push(new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("HoleWellSedi0.png"), 0, 0, 252, 10))))
            this._UIinventory15On[44].push(1)
            attachImageToActor(this._UIinventory15[44][floor(this._DRI
              + 10)], this.actor, round(361
              - 18 * round(this._DN1 - 6)), round(153
              + -16 * this._DRI), 1)
            this._UIinventory15[43].push(addImgInst("HoleWellFill.png"))
            this._UIinventory15On[43].push(1)
            attachImageToActor(this._UIinventory15[43][floor(this._DRI)], this.actor, round(361
              - 18 * round(this._DN1 - 6)
              + this._DN2), round(153 + -16
              * this._DRI), 1)
            if this._DN2 == 0:
                AdjustImgInst(
                    "width", this._UIinventory15[43][floor(this._DRI)], 100
                    * round(
                        42
                        * max(
                            min(
                                (
                                    CustomLists.HolesInfo[21 = SedimentMax][floor(this._DRI)]
                                      - -1
                                    * save.Holes[9][floor(this._DRI)]
                                )
                                / CustomLists.HolesInfo[21 = SedimentMax][floor(this._DRI)], 1
                            ), 0
                        ) * this._DN1
                    )
                )
            else:
                AdjustImgInst(
                    "width", this._UIinventory15[43][floor(this._DRI)], -100
                    * round(
                        42
                        * max(
                            min(
                                (
                                    Holes("SedimentMax", this._DRI, 0)
                                    - save.Holes[9][floor(this._DRI)]
                                )
                                / Holes("SedimentMax", this._DRI, 0), 1
                            ), 0
                        ) * this._DN1
                    )
                )
    if str(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]) in ["1", "7", "11", "16"]:
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 1:
            this._DN1 = 0
        elif save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 7:
            this._DN1 = 1
        elif save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 11:
            this._DN1 = 2
        else:
            this._DN1 = 3
        this._UIinventory15[42].push(addImgInst("HoleMine" + this._DN1 + ".png"))
        this._UIinventory15[42].push(addImgInst("HoleMineBar" + this._DN1 + ".png"))
        this._UIinventory15[42].push(addImgInst("HoleCaveBG.png"))
        this._UIinventory15On[42].push(1)
        this._UIinventory15On[42].push(1)
        this._UIinventory15On[42].push(1)
        attachImageToActor(this._UIinventory15[42][2], this.actor, 354, 23, 1)
        attachImageToActor(this._UIinventory15[42][0], this.actor, 186, 87, 1)
        attachImageToActor(this._UIinventory15[42][1], this.actor, 770, 143, 1)
        AdjustImgInst(
            "width", this._UIinventory15[42][1], 100
            * round(
                -580
                * max(
                    min(
                        save.Holes[11][round(2 * this._DN1)]
                        / Holes("TotalOreREQ", this._DN1, 0), 1
                    ), 0
                )
            )
        )
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 2:
        this._GenINFO[56] = -1
        this._GenINFO[57] = -1
        this._GenINFO[58] = -1
        this._UIinventory15[42].push(addImgInst("HoleFight.png"))
        this._UIinventory15On[42].push(1)
        this._UIinventory15[42].push(addImgInst("HoleFightAmpSel.png"))
        this._UIinventory15On[42].push(1)
        attachImageToActor(this._UIinventory15[42][0], this.actor, 206, 18, 1)
        attachImageToActor(this._UIinventory15[42][1], this.actor, 0, -118, 1)
        for index3 in range(floor(Holes("AmpStonesOwned", 0, 0))):
            this._UIinventory15[43].push(addImgInst("HoleFightAmp" + index3 + ".png"))
            this._UIinventory15On[43].push(1)
            attachImageToActor(this._UIinventory15[43][index3], this.actor, round(414
              + 40 * index3), round(56 + -11.5
              * pow(-1, index3)), 1)
            GrowImgInstREAL(this._UIinventory15[43][index3], 1, 1, 1, "OriginCentered")
    if str(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]) in ["3", "9", "12", "18"]:
        this._GenINFO[74] = ""
        this._GenINFO[89] = 0
        this._UIinventory15[42].push(addImgInst("HoleMonuBGa.png"))
        this._UIinventory15[42].push(addImgInst("HoleMonuBGb.png"))
        this._UIinventory15[42].push(addImgInst("HoleCaveBG.png"))
        this._UIinventory15[42].push(addImgInst("HoleMonuBGc.png"))
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 3:
            this._DN4 = 0
            this._GenINFO[71] = 0
            this._GenINFO[72] = 0
        elif save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 9:
            this._DN4 = 1
            this._GenINFO[71] = 25
            this._GenINFO[72] = 212
        elif save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 12:
            this._DN4 = 2
            this._GenINFO[71] = 120
            this._GenINFO[72] = 130
        else:
            this._DN4 = 3
            this._GenINFO[71] = 0
            this._GenINFO[72] = -40
        if this._GenINFO[71] != 0:
            setFilterForImage(
                this._UIinventory15[42][0],
                createHueFilter(this._GenINFO[71])
            )
        if this._GenINFO[72] != 0:
            setFilterForImage(
                this._UIinventory15[42][1],
                createHueFilter(this._GenINFO[72])
            )
        attachImageToActor(this._UIinventory15[42][0], this.actor, 14, 10, 1)
        attachImageToActor(this._UIinventory15[42][1], this.actor, 610, 12, 1)
        attachImageToActor(this._UIinventory15[42][3], this.actor, 610, 12, 1)
        attachImageToActor(this._UIinventory15[42][2], this.actor, 354, 46, 1)
        this._UIinventory15On[42].push(1)
        this._UIinventory15On[42].push(1)
        this._UIinventory15On[42].push(1)
        this._UIinventory15On[42].push(1)
        for index4 in range(8):
            this._DRI = index4
            this._DN1 = 0
            for index5 in range(8):
                this._DN2 = this._DN1
                this._DN1 = min(314, this._DN1 + randomInt(35, 44))
                if index5 == 7:
                    this._DN1 = 314
                this._UIinventory15[43].push(new BitmapWrapper(new Bitmap(getSubImage(getExternalImage("HoleMonuBlock" + this._DN4 + ".png"), round(this._DN2), 0, round(this._DN1 - this._DN2), 28))))
                attachImageToActor(this._UIinventory15[43][round(index5
                  + 8 * this._DRI)], this.actor, round(22
                  + this._DN2), round(78 + 30
                  * this._DRI), 1)
                GrowImgInstREAL(this._UIinventory15[43][round(index5
                  + 8 * this._DRI)], 1, 1, 1, "OriginCentered")
                this._UIinventory15On[43].push(1)
                if save.Holes[14][round(1 + 2 * this._DN4)] > this._DRI:
                    this._UIinventory15[43][round(index5 + 8 * this._DRI)].set_alpha(0)
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 4:
        if len(this._UIinventory15[42]) == 0:
            this._UIinventory15[42].push(addImgInst("HoleBellBG.png"))
            this._UIinventory15[42].push(addImgInst("Blank.png"))
            this._UIinventory15[42].push(addImgInst("Blank.png"))
            this._UIinventory15[42].push(addImgInst("Blank.png"))
            this._UIinventory15[42].push(addImgInst("Blank.png"))
            attachImageToActor(this._UIinventory15[42][0], this.actor, 11, 8, 1)
            this._UIinventory15On[42].push(1)
            attachImageToActor(this._UIinventory15[42][1], this.actor, 11, 8, 1)
            this._UIinventory15On[42].push(1)
            attachImageToActor(this._UIinventory15[42][2], this.actor, 11, 8, 1)
            this._UIinventory15On[42].push(1)
            attachImageToActor(this._UIinventory15[42][3], this.actor, 11, 8, 1)
            this._UIinventory15On[42].push(1)
            attachImageToActor(this._UIinventory15[42][4], this.actor, 11, 8, 1)
            this._UIinventory15On[42].push(1)
            for n in range(12):
                this._UIinventory15[43].push(addImgInst("HoleBellUpg.png"))
                attachImageToActor(this._UIinventory15[43][n], this.actor, round(127
                  * floor(n / 2) + 187 * floor(n / 6)
                  + 7), round(181 + 64 * (n - 2 * floor(n / 2))), 1)
                this._UIinventory15[43][n].set_alpha(0)
                if save.Holes[17][n] > 0:
                    fadeImageTo(this._UIinventory15[43][n], 1, 0.4
                      + 0.2 * ceil(n / 2), Easing.expoIn)
                this._UIinventory15On[43].push(1)
            for n in range(20):
                this._UIinventory15[44].push(addImgInst("ParticleY.png"))
                this._UIinventory15On[44].push(0)
        this._DT1 = "HoleBellBack,HoleBellFill,HoleBellCover,HoleBellAction,"
        for n in range(4):
            if this._UIinventory15On[42][n + 1] == 1:
                removeImage(this._UIinventory15[42][n + 1])
                this._UIinventory15[42][n
                  + 1] = addImgInst(this._DT1.split(",")[n]
                  + (save.Holes[11][19] + ".png"))
                attachImageToActor(this._UIinventory15[42][n
                  + 1], this.actor, round(47
                  - 22 * floor(n / 3)), round(34
                  - 3 * floor(n / 2) + 96 * floor(n / 3)), 1)
        AdjustImgInst("height", this._UIinventory15[42][2], 0)
        GrowImgInstREAL(
            this._UIinventory15[42][2], 100, 100
            * min(
                save.Holes[18][floor(2 * save.Holes[11][19])]
                / Holes(
                    "BellEXPreq",
                    save.Holes[11][19], 0
                ), 1
            ), 1.8, "Normal Out"
        )
        GrowImgInstREAL(this._UIinventory15[42][4], 1, 1, 1, "OriginCentered")
        this._GenINFO[101] = 250
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 5:
        this._GenINFO[105] = 0
        while len(this._GenINFO[103]) < Holes("StringSlots", 0, 0):
            this._GenINFO[103].push(0)
        this._GenINFO[111] = []
        this._GenINFO[113] = 0
        for n in range(floor(Holes("StringSlots", 0, 0))):
            this._GenINFO[111].push(0)
        this._UIinventory15[42].push(addImgInst("HoleCaveBGb.png"))
        this._UIinventory15[42].push(addImgInst("HoleHarpBG.png"))
        this._UIinventory15[42].push(addImgInst("HoleHarpDark.png"))
        this._UIinventory15[42].push(addImgInst("HoleCaveBGc.png"))
        attachImageToActor(this._UIinventory15[42][2], this.actor, 0, 0, 1)
        attachImageToActor(this._UIinventory15[42][0], this.actor, 0, 6, 1)
        attachImageToActor(this._UIinventory15[42][1], this.actor, 221, 46, 1)
        attachImageToActor(this._UIinventory15[42][3], this.actor, 960, 200, 1)
        this._UIinventory15[42][2].set_alpha(0)
        fadeImageTo(this._UIinventory15[42][2], 1, 0.3, Easing.linear)
        this._UIinventory15On[42].push(1)
        this._UIinventory15On[42].push(1)
        this._UIinventory15On[42].push(1)
        this._UIinventory15On[42].push(1)
        i = 0
        while i < floor(Holes("StringTypesOwned", 0, 0)):
            n = [i++]
            this._UIinventory15[43].push(addImgInst("HoleHarpStrLV" + n[0] + ".png"))
            attachImageToActor(this._UIinventory15[43][2
              * n[0]], this.actor, 778, round(12 + 27 * n[0]), 1)
            this._UIinventory15On[43].push(1)
            this._UIinventory15[43].push(addImgInst("HoleHarpFill.png"))
            attachImageToActor(this._UIinventory15[43][2
              * n[0] + 1], this.actor, 948, round(28 + 27 * n[0]), 1)
            this._UIinventory15On[43].push(1)
            AdjustImgInst("width", this._UIinventory15[43][2 * n[0] + 1], -13400)
            runLater(60 * n[0], this.actor) with t = n:
                if len(this._UIinventory15[43]) != 0:
                    GrowImgInstREAL(
                        this._UIinventory15[43][2 * t[0] + 1], -100
                        * round(
                            134
                            * max(
                                0, 1
                                - save.Holes[19][round(2 * t[0] + 1)]
                                / Holes("HarpStringExpREQ", t[0], 0)
                            )
                        ), 100, 0.5, "Normal Out"
                    )
            this._GenINFO[108] = 120
        for n in range(floor(Holes("StringSlots", 0, 0))):
            this._UIinventory15[44].push(addImgInst("HoleHarpStr"
              + save.Holes[20][n] + ".png"))
            GrowImgInstREAL(this._UIinventory15[44][3 * n], 1, 1, 1, "OriginCentered")
            attachImageToActor(
                this._UIinventory15[44][3 * n], this.actor,
                round(Holes("StringXpos", n, 0) + -5), 59, 1
            )
            this._UIinventory15[44].push(addImgInst("HoleHarpStrB.png"))
            attachImageToActor(
                this._UIinventory15[44][3 * n + 1], this.actor,
                round(Holes("StringXpos", n, 0) + 4), 59, 1
            )
            this._UIinventory15[44].push(addImgInst("HoleHarpStrA.png"))
            attachImageToActor(
                this._UIinventory15[44][3 * n + 2], this.actor,
                round(Holes("StringXpos", n, 0) + -5), 59, 1
            )
            this._UIinventory15On[44].push(1)
            this._UIinventory15On[44].push(1)
            this._UIinventory15On[44].push(1)
        this._TRIGGEREDtext = "a"
        this._customEvent_CavernStuffz2()
    this._TRIGGEREDtext = "b"
    this._customEvent_CavernStuffz2()
if "f" in this._TRIGGEREDtext:
    this._DN4 = StringTools.replace(this._TRIGGEREDtext, "f", "")
    PlaySound(
        "Harp_"
        + save.Holes[20][floor(this._DN4)]
    )
    this._GenINFO[106] = 1
    AdjustImgInst("width", this._UIinventory15[44][floor(3 * this._DN4)], 250)
    this._UIinventory15[44][floor(3 * this._DN4)].set_alpha(0.4)
    GrowImgInstREAL(this._UIinventory15[44][floor(3
      * this._DN4)], 100, 100, 1.7, "none")
    fadeImageTo(this._UIinventory15[44][floor(3 * this._DN4)], 1, 1.7, Easing.linear)
    this._UIinventory15[44][floor(3 * this._DN4 + 1)].set_alpha(0.1)
    fadeImageTo(this._UIinventory15[44][floor(3
      * this._DN4 + 1)], 1, 1.7, Easing.quadIn)
    this._GenINFO[103][floor(this._DN4)] = 20
    if save.Holes[11][22] >= 100 and this._GenINFO[113] == 0:
        save.OptionsListAccount[405] = 1
        save.Holes[11][22] = 0
        this._GenINFO[113] = 1
        for index6 in range(len(this._GenINFO[111])):
            this._GenINFO[111][index6] = 0
        this._GenINFO[128] = 0
    if this._GenINFO[113] == 1 and this._GenINFO[111][floor(this._DN4)] == 0:
        this._GenINFO[111][floor(this._DN4)] = 1
        this._DL2 = []
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2.push(0)
        this._DL2[3] = 1
        if save.Holes[20][floor(this._DN4)] == 0:
            this._DL2[0] = 1
            this._DL2[1] = round(save.Holes[11][21])
            this._DL2[2] = Holes("HarpNoteProduced", 0, 0)
        elif save.Holes[20][floor(this._DN4)] == 3:
            this._DL2[0] = 3
            this._DL2[1] = round(save.Holes[11][21] - 1)
            this._DL2[2] = Holes("HarpNoteProduced", 1, 0)
        elif save.Holes[20][floor(this._DN4)] == 5:
            this._DL2[0] = round(1 + save.Holes[11][20])
            this._DL2[1] = 0
            this._DL2[2] = Holes("HarpNoteProduced", 2, 0)
        else:
            this._DL2[0] = 0
        for n in range(floor(this._DL2[0])):
            this._DL1 = []
            this._DL1.push(max(0, min(save.Holes[11][20], round(this._DL2[1] + n))))
            this._DL1.push(500)
            this._DL1.push(this._DL2[2] * this._DL2[3])
            this._DL1.push(addImgInst("HoleHarpNote" + this._DL1[0] + ".png"))
            this._DL1.push(randomInt(0, 359))
            this._DL1.push(randomInt(20, 90))
            attachImageToActor(
                this._DL1[3], this.actor,
                floor(Holes("StringXpos", this._DN4, 0) - 16),
                floor(getMouseY()), 1
            )
            GrowImgInstREAL(this._DL1[3], 1, 1, 1, "OriginCentered")
            moveImageBy(
                this._DL1[3],
                Math.cos(0.01745329251994278 * this._DL1[4]) * this._DL1[5],
                Math.sin(0.01745329251994278 * this._DL1[4])
                  * this._DL1[5], randomFloatBetween(1.5, 3), Easing.quadOut
            )
            GrowImgInstREAL(this._DL1[3], 200, 200, 1, "Bounce Out")
            this._GenINFO[107].push(this._DL1)
            if save.Holes[9][round(10 + this._DL1[0])] < 0:
                save.Holes[9][round(10 + this._DL1[0])] = 0
            save.Holes[9][round(10 + this._DL1[0])] += this._DL1[2]
        if save.Holes[20][floor(this._DN4)] == 1
            and randomFloat() < Holes("HarpOpalOdds", 0, 0):
            save.Holes[7][5] = round(save.Holes[7][5] + 1)
            this._DN1 = Holes(
                "createOpal",
                Holes("StringXpos", this._DN4, 0) - 16, 220
            )
        save.Holes[19][round(2 * save.Holes[20][floor(this._DN4)]
          + 1)] += Holes("HarpEXPgain", 0, 0)
          * this._DL2[3]
        this._GenINFO[108] = -100
        if save.Holes[20][floor(this._DN4)] == 4:
            i = 0
            while i < floor(Holes("StringTypesOwned", 0, 0)):
                n = i
                i += 1
                if n != 4:
                    save.Holes[19][round(2 * n + 1)] += Holes("HarpEXPgain", 0, 0)
                      * this._DL2[3]
        for n in range(len(this._GenINFO[111])):
            if this._GenINFO[111][n] == 0:
                break
            if n == round(len(this._GenINFO[111]) - 1):
                this._GenINFO[113] = 0
        this._GenINFO[128] += 1
if "d" in this._TRIGGEREDtext:
    this._GenINFO[69] = round(save.GemItemsPurchased[5]
      + Summoning("GrimoireUpgBonus", 11, 0)
      + (25 * Companions(13 = Samurai Guardian)
      + (Windwalker("CompassBonus", 52, 0)
      + (floor(Thingies("EmperorBon", 3, 0) + Holes("B_UPG", 102, 1)) + (ArcaneType("ArcaneUpgBonus", 25, 0) + SushiStuff("RoG_BonusQTY", 56, 0))))))
    for index7 in range(len(save.Holes[7])):
        this._GenINFO[69] = round(this._GenINFO[69] + save.Holes[7][index7])
    this._GenINFO[69] = round(this._GenINFO[69] - save.Holes[3][0])
    this._GenINFO[69] = round(this._GenINFO[69] - save.Holes[3][1])
    this._GenINFO[69] = round(this._GenINFO[69] - save.Holes[3][2])
    this._GenINFO[69] = round(this._GenINFO[69] - save.Holes[3][3])
    this._GenINFO[69] = round(this._GenINFO[69] - save.Holes[3][4])
    this._GenINFO[69] = round(this._GenINFO[69] - save.Holes[3][5])
    this._GenINFO[69] = round(this._GenINFO[69] - save.Holes[3][6])
    this._GenINFO[69] = round(this._GenINFO[69] - save.Holes[3][7])
if "e" in this._TRIGGEREDtext:
    if "e1" == this._TRIGGEREDtext:
        i = 0
        while i < 2:
            n = [i++]
            if this._UIinventory15On[50][round(11 + n[0])] == 0:
                attachImageToActor(
                    this._UIinventory15[50][round(11 + n[0])],
                    save.OriginPixelActor[7], round(290 + 215 * n[0]), 112, 1
                )
                GrowImgInstREAL(this._UIinventory15[50][round(11
                  + n[0])], 1, 1, 1, "OriginCentered")
            this._UIinventory15On[50][round(11 + n[0])] = 1
            this._UIinventory15[50][round(11 + n[0])].set_alpha(0)
            runLater(150 * n[0], this.actor) with i = n:
                fadeImageTo(this._UIinventory15[50][round(11
                  + i[0])], 1, 1, Easing.linear)
        this._GenINFO[87][1] = -0.3
        this._GenINFO[87][3] = -0.6
        this._GenINFO[87][5] = -0.8999999999999999
    if "e2" == this._TRIGGEREDtext:
        fadeImageTo(this._UIinventory15[50][11], 0, 1, Easing.expoIn)
        fadeImageTo(this._UIinventory15[50][12], 0, 1, Easing.expoIn)
    if "e3" == this._TRIGGEREDtext:
        i = 0
        while i < 30:
            s = [i++]
            if this._UIinventory15On[50][round(24 + s[0])] == 1:
                removeImage(this._UIinventory15[50][round(24 + s[0])])
            runLater(70 * s[0], this.actor) with i = s given n:
                if this._GenINFO[77] > 0:
                    this._UIinventory15[50][round(24
                      + i[0])] = addImgInst(str(RunCodeOfType("Bravery_EnemyName")).charAt(i[0])
                      + "_w.png")
                    attachImageToActor(
                        this._UIinventory15[50][round(24 + i[0])],
                        save.OriginPixelActor[7],
                        round(480 - 13.5 * (len(str(RunCodeOfType("Bravery_EnemyName")))
                          - 1) + (27 * i[0] + randomInt(-20, 20))), 40
                          + randomInt(-20, 20), 1
                    )
                    this._UIinventory15On[50][round(24 + i[0])] = 1
                    this._UIinventory15[50][round(24 + i[0])].set_alpha(0)
                    fadeImageTo(this._UIinventory15[50][round(24
                      + i[0])], 1, 1.3, Easing.quadOut)
                    GrowImgInstREAL(this._UIinventory15[50][round(24
                      + i[0])], 1, 1, 1, "OriginCentered")
                    AdjustImgInst("width", this._UIinventory15[50][round(24 + i[0])], 0)
                    AdjustImgInst("height", this._UIinventory15[50][round(24
                      + i[0])], 0)
                    GrowImgInstREAL(this._UIinventory15[50][round(24
                      + i[0])], 600, 600, 1, "Strong Out")
                    runLater(800, this.actor) with i = i:
                        GrowImgInstREAL(this._UIinventory15[50][round(24
                          + i[0])], 250, 250, 0.4, "Strong In")
                        moveImageTo(
                            this._UIinventory15[50][round(24 + i[0])],
                            round(480 - 13.5 * (len(str(RunCodeOfType("Bravery_EnemyName")))
                              - 1) + 27 * i[0]), 40, 0.4, Easing.expoIn
                        )
                    runLater(1200, this.actor) with t = i:
                        GrowImgInstREAL(this._UIinventory15[50][round(24
                          + t[0])], 300, 300, 0.1, "none")
                    if i[0] == 0:
                        runLater(1200, this.actor):
                            startShakingScreen(0.01, 0.07 * 21)
        if this._UIinventory15On[50][22] == 0:
            attachImageToActor(
                this._UIinventory15[50][22],
                save.OriginPixelActor[7], 245, 128, 1
            )
        if this._UIinventory15On[50][23] == 0:
            attachImageToActor(
                this._UIinventory15[50][23],
                save.OriginPixelActor[7], 719, 130, 1
            )
            AdjustImgInst("width", this._UIinventory15[50][23], 0)
        this._UIinventory15[50][22].set_alpha(0)
        if this._GenINFO[77] > 0:
            this._UIinventory15[50][23].set_alpha(1)
        this._UIinventory15On[50][22] = 1
        this._UIinventory15On[50][23] = 1
        runLater(2000, this.actor):
            if this._GenINFO[77] > 0:
                fadeImageTo(this._UIinventory15[50][22], 1, 0.75, Easing.linear)
        for n in range(floor(Holes("Bravery_SwordsOwned", 0, 0))):
            if this._UIinventory15On[50][round(1 + n)] == 0:
                attachImageToActor(
                    this._UIinventory15[50][round(1 + n)],
                    save.OriginPixelActor[7],
                    round(430 - 51.5 * (Holes("Bravery_SwordsOwned", 0, 0) - 1)
                      + 103 * n), 154, 1
                )
            setXForImage(
                this._UIinventory15[50][round(1 + n)],
                round(430 - 51.5 * (Holes("Bravery_SwordsOwned", 0, 0) - 1) + 103 * n)
            )
        i = 0
        while i < floor(Holes("Bravery_SwordsOwned", 0, 0)):
            n = [i++]
            if this._UIinventory15On[50][round(13 + n[0])] == 0:
                attachImageToActor(
                    this._UIinventory15[50][round(13 + n[0])],
                    save.OriginPixelActor[7],
                    round(450 - 51.5 * (Holes("Bravery_SwordsOwned", 0, 0) - 1)
                      + 103 * n[0]), 158, 1
                )
            setXForImage(
                this._UIinventory15[50][round(13 + n[0])],
                round(450 - 51.5 * (Holes("Bravery_SwordsOwned", 0, 0) - 1)
                  + 103 * n[0])
            )
            setYForImage(this._UIinventory15[50][round(13 + n[0])], 158)
            this._UIinventory15On[50][round(13 + n[0])] = 1
            this._UIinventory15On[50][round(1 + n[0])] = 1
            this._UIinventory15[50][round(13 + n[0])].set_alpha(0)
            this._UIinventory15[50][round(1 + n[0])].set_alpha(0)
            GrowImgInstREAL(this._UIinventory15[50][round(13
              + n[0])], 100, 100, 0.01, "none")
            runLater(150 * n[0], this.actor) with i = n:
                if this._GenINFO[77] > 0:
                    fadeImageTo(this._UIinventory15[50][round(13
                      + i[0])], 1, 0.5, Easing.linear)
                    fadeImageTo(this._UIinventory15[50][round(1
                      + i[0])], 1, 0.5, Easing.linear)
    if "e4" == this._TRIGGEREDtext:
        for s in range(9):
            if this._UIinventory15On[50][round(1 + s)] == 1:
                fadeImageTo(this._UIinventory15[50][round(1
                  + s)], 0, 0.3, Easing.linear)
        for s in range(41):
            if this._UIinventory15On[50][round(13 + s)] == 1:
                fadeImageTo(this._UIinventory15[50][round(13
                  + s)], 0, 0.3, Easing.linear)
    if "e5" == this._TRIGGEREDtext:
        runLater(300, this.actor) given i:
            runLater(100, this.actor):
                fadeImageTo(this._UIinventory15[50][1], 1, 1, Easing.linear)
            runLater(300.00000000000006, this.actor):
                fadeImageTo(this._UIinventory15[50][2], 1, 1, Easing.linear)
            runLater(500, this.actor):
                fadeImageTo(this._UIinventory15[50][3], 1, 1, Easing.linear)
        runLater(1100, this.actor) given i:
            for index8 in range(3):
                setXForImage(this._UIinventory15[50][round(1
                  + index8)], round(327 + 103
                  * index8))
                if this._UIinventory15On[50][round(55 + index8)] == 1:
                    removeImage(this._UIinventory15[50][round(55 + index8)])
                    this._UIinventory15On[50][round(55 + index8)] = 0
                    this._UIinventory15[50][round(55
                      + index8)] = addImgInst("HoleBraveryChest.png")
                    if this._GenINFO[91][index8 + 6] == 1:
                        this._UIinventory15[50][round(55
                          + index8)] = addImgInst("HoleBraveryChestB.png")
                    GrowImgInstREAL(this._UIinventory15[50][round(55
                      + index8)], 1, 1, 1, "OriginCentered")
                if this._UIinventory15On[50][round(55 + index8)] == 0:
                    attachImageToActor(
                        this._UIinventory15[50][round(55 + index8)],
                        save.OriginPixelActor[7], round(340 + 103 * index8), 146, 1
                    )
                this._UIinventory15[50][round(55 + index8)].set_alpha(1)
                this._UIinventory15On[50][round(55 + index8)] = 1
                AdjustImgInst("width", this._UIinventory15[50][round(55 + index8)], 0)
                AdjustImgInst("height", this._UIinventory15[50][round(55 + index8)], 0)
                GrowImgInstREAL(this._UIinventory15[50][round(55
                  + index8)], 95, 95, 1, "Bounce Out")
                this._UIinventory15[50][round(55 + index8)].set_rotation(90)
                spinImageTo(this._UIinventory15[50][round(55
                  + index8)], 360, 1, Easing.expoOut)
        if this._UIinventory15On[50][54] == 0:
            attachImageToActor(
                this._UIinventory15[50][54],
                save.OriginPixelActor[7], 410, 23, 1
            )
            GrowImgInstREAL(this._UIinventory15[50][54], 1, 1, 1, "OriginCentered")
        this._UIinventory15[50][54].set_alpha(1)
        this._UIinventory15On[50][54] = 1
        AdjustImgInst("width", this._UIinventory15[50][54], 0)
        AdjustImgInst("height", this._UIinventory15[50][54], 0)
        GrowImgInstREAL(this._UIinventory15[50][54], 100, 100, 2.5, "Bounce Out")
    if "e6" == this._TRIGGEREDtext:
        fadeImageTo(this._UIinventory15[50][54], 0, 0.3, Easing.linear)
        fadeImageTo(this._UIinventory15[50][1], 0, 0.3, Easing.linear)
        fadeImageTo(this._UIinventory15[50][2], 0, 0.3, Easing.linear)
        fadeImageTo(this._UIinventory15[50][3], 0, 0.3, Easing.linear)
```

**Uses:** `AdjustImgInst`, `ArcaneType`, `Companions`, `GrowImgInstREAL`, `Holes`, `Holes2`, `PlaySound`, `RunCodeOfType`, `Summoning`, `SushiStuff`, `Thingies`, `Windwalker`, `_customEvent_CavernStuffz2`, `addImgInst`, `charAt`, `indexOf`, `push`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `CustomLists`, `DNSM`, `GemItemsPurchased`, `GetPlayersUsernames`, `Holes`, `MenuType2`, `OptionsListAccount`, `OriginPixelActor`, `UserInfo`  

### _customEvent_CavernStuffz2

**Tables:** `HolesInfo[41][*]`, `HolesInfo[48][*]`, `HolesInfo[62]`, `HolesInfo[62][*]`

```python
Jars_entry6 = save.Jars[floor(this._DRI)][4]
Jars_entry5 = save.Jars[floor(this._DRI)][0]
Jars_entry4 = save.Jars[floor(this._DRI)][3]
Jars_entry3 = save.Jars[floor(this._DRI)][2]
Jars_entry2 = save.Jars[floor(this._DRI)][1]
entry_entry = floor(Jars_entry5)
HolesInfo_entry = str(CustomLists.HolesInfo[62][floor(this._GenINFO[141])])
if "a" in this._TRIGGEREDtext:
    this._GenINFO[129] = 0
    this._DL1 = []
    for index in range(floor(Holes("StringSlots", 0, 0))):
        if save.Holes[20][index] not in this._DL1:
            this._DL1.push(save.Holes[20][index])
            this._GenINFO[129] += 1
if "b" in this._TRIGGEREDtext:
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 8:
        this._GenINFO[117] = -1
        this._UIinventory15[42].push(addImgInst("HoleShroomBG.png"))
        attachImageToActor(this._UIinventory15[42][0], this.actor, 314, 30, 1)
        this._UIinventory15On[42].push(1)
        i = 0
        this._GenINFO[114] = 0
        while i < 80:
            r = [i++]
            runLater(10 * r[0], this.actor) with t = r given i:
                if round(this._GenINFO[114]) == t[0]
                    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 8
                    and save.MenuType2 == 69:
                    this._GenINFO[114] += 1
                    this._UIinventory15[43].push(addImgInst("HoleShroomSpark.png"))
                    attachImageToActor(this._UIinventory15[43][t[0]], this.actor, randomInt(330, 630), randomInt(147, 147), 1)
                    this._UIinventory15[43][t[0]].set_alpha(0)
                    setOrderForImage(
                        this._UIinventory15[43][t[0]],
                        round(1 + getOrderForImage(this._UIinventory15[42][0]))
                    )
                    this._UIinventory15On[43].push(1)
                    this._DN1 = 25 * randomInt(3, 8)
                    GrowImgInst(this._UIinventory15[43][t[0]], this._DN1, this._DN1, 0.1)
        this._UIinventory15[42].push(addImgInst("HoleShroomBGb.png"))
        attachImageToActor(this._UIinventory15[42][1], this.actor, 327, 61, 1)
        this._UIinventory15On[42].push(1)
        this._UIinventory15[42].push(addImgInst("HoleShroomBTN.png"))
        attachImageToActor(this._UIinventory15[42][2], this.actor, 389, 116, 1)
        this._UIinventory15On[42].push(1)
        this._TRIGGEREDtext = "c"
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 6:
        this._GenINFO[115] = -1
        this._DT1 = "687,252,739,251,792,240,780,175,931,197,884,69,584,121,688,55,488,85,347,141,291,57,204,153,83,89,4,179"
        for s in range(14):
            this._UIinventory15[42].push(addImgInst("HoleCloud.png"))
            attachImageToActor(this._UIinventory15[42][s], this.actor, floor(-75
              + this._DT1.split(",")[2 * s]), floor(-75
              + this._DT1.split(",")[2 * s
              + 1]), 1)
            this._UIinventory15On[42].push(1)
            this._UIinventory15[42][s].set_alpha(0)
            fadeImageTo(this._UIinventory15[42][s], 1, 0.35 + 0.06 * s, Easing.expoIn)
            GrowImgInstREAL(this._UIinventory15[42][s], 1, 1, 1, "OriginCentered")
            AdjustImgInst("width", this._UIinventory15[42][s], 0)
            AdjustImgInst("height", this._UIinventory15[42][s], 0)
            if s == 0 or s == 1:
                GrowImgInstREAL(this._UIinventory15[42][s], 50, 50, 0.5
                  + 0.06 * s, "None")
            elif s == 2 or s == 4:
                GrowImgInstREAL(this._UIinventory15[42][s], 100, 100, 0.5
                  + 0.06 * s, "None")
            else:
                GrowImgInstREAL(this._UIinventory15[42][s], 200, 200, 0.5
                  + 0.06 * s, "None")
        i = 0
        this._GenINFO[114] = 0
        while i < 250:
            s = [i++]
            runLater(10 * s[0], this.actor) with t = s:
                if round(this._GenINFO[114]) == t[0]
                    and save.MenuType2 == 69
                    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 6:
                    this._GenINFO[114] += 1
                    if randomInt(1, 17) == 1:
                        this._UIinventory15[43].push(addImgInst("HoleLampSpk0.png"))
                    else:
                        this._UIinventory15[43].push(addImgInst("HoleLampSpk1.png"))
                    attachImageToActor(this._UIinventory15[43][t[0]], this.actor, randomInt(0, 960), randomInt(0, 250), 1)
                    setOrderForImage(
                        this._UIinventory15[43][t[0]],
                        getOrderForImage(this._UIinventory15[42][13])
                    )
                    this._UIinventory15[43][t[0]].set_alpha(0)
                    this._UIinventory15On[43].push(1)
        this._UIinventory15[44].push(addImgInst("HoleLampBG.png"))
        attachImageToActor(this._UIinventory15[44][0], this.actor, 9, -100, 1)
        this._UIinventory15On[44].push(1)
        moveImageTo(this._UIinventory15[44][0], 9, 9, 1.4, Easing.quadOut)
        this._UIinventory15[44][0].set_alpha(0)
        fadeImageTo(this._UIinventory15[44][0], 1, 1.4, Easing.expoIn)
        this._UIinventory15[44].push(addImgInst("HoleLampWish.png"))
        attachImageToActor(this._UIinventory15[44][1], this.actor, 226, 151, 1)
        this._UIinventory15[44][1].set_alpha(0)
        GrowImgInstREAL(this._UIinventory15[44][1], 1, 1, 1, "OriginCentered")
        this._UIinventory15On[44].push(1)
        this._GenINFO[116] = []
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        this._GenINFO[116].push(0)
        for index2 in range(12):
            this._UIinventory15[45].push(addImgInst("HoleLampUpg" + index2 + ".png"))
            attachImageToActor(
                this._UIinventory15[45][index2], this.actor,
                round(CustomLists.HolesInfo[48][2 * index2]),
                round(CustomLists.HolesInfo[48][2 * index2 + 1] - 10), 1
            )
            this._UIinventory15On[45].push(1)
            this._UIinventory15[45][index2].set_alpha(0)
            if save.Holes[11][24] >= index2:
                fadeImageTo(this._UIinventory15[45][index2], 1, 1.35
                  + 0.06 * index2, Easing.expoIn)
            GrowImgInstREAL(this._UIinventory15[45][index2], 1, 1, 1, "OriginCentered")
    this._TRIGGEREDtext = "b"
    this._customEvent_CavernStuffz3()
if "c" in this._TRIGGEREDtext:
    for r in range(len(this._UIinventory15[44])):
        if this._UIinventory15On[44][r] == 1:
            removeImage(this._UIinventory15[44][r])
    this._UIinventory15[44] = []
    this._UIinventory15On[44] = []
    this._DN1 = Holes("MushKillsLeft", 0, 0)
    this._DT1 = if this._DN1 < 2000000000
        then "MUSHROOMS_LEFT;" + CommaNotation(ceil(this._DN1))
        else "MUSHROOMS_LEFT;" + CommaNotation(ceil(this._DN1 / 1000000000)) + "BILLION"
    this._DN1 = 0
    for r in range(len(this._DT1)):
        if "," == this._DT1.charAt(r):
            this._UIinventory15[44].push(addImgInst("comma_w.png"))
        else:
            this._UIinventory15[44].push(addImgInst(this._DT1.charAt(r) + "_w.png"))
        attachImageToActor(
            this._UIinventory15[44][r], this.actor, round(483
              - 4.5 * len(this._DT1) + this._DN1
              + 9 * r),
            round(91 + 2 * Trigg("sin", -0.06 * r, 1.2)), 1
        )
        this._UIinventory15On[44].push(1)
        this._UIinventory15[44][r].set_alpha(0.6)
        if "," == this._DT1.charAt(r):
            this._DN1 -= 5
        if ";" == this._DT1.charAt(r):
            this._DN1 += 3
if "h" in this._TRIGGEREDtext:
    if str(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]) in ["3", "9", "12", "18"]:
        save.AFKtarget = CustomLists.HolesInfo[41][["3", "9", "12", "18"].indexOf(str(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]))]
          + "_Monument"
    if str(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]) in ["1", "7", "11", "16"]:
        save.AFKtarget = str(["Motherlode", "Bug14", "MotherlodeTREE", "MotherlodeFISH"][["1", "7", "11", "16"].indexOf(str(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]))])
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 8:
        save.AFKtarget = "caveB"
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 14:
        save.AFKtarget = "caveC"
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17:
        save.AFKtarget = "caveD"
if "f" in this._TRIGGEREDtext:
    if "f1" == this._TRIGGEREDtext:
        this._GenINFO[141] = randomInt(0, round(len(CustomLists.HolesInfo[62]) - 1))
        if "TimeBizInvestT" in this._GenINFO[143]:
            temp = this._GenINFO[143]
            temp.TimeBizInvestT = round(this._GenINFO[143].TimeBizInvestT + -1)
            if this._GenINFO[143].TimeBizInvestT <= 0:
                this._GenINFO[133] = round(this._GenINFO[133]
                  + 2.5 * this._GenINFO[143].TimeBizInvestQ)
                if "TimeBizInvestQ" in this._GenINFO[143]:
                    deletei.TimeBizInvestQ
                if "TimeBizInvestT" in this._GenINFO[143]:
                    deletei.TimeBizInvestT
        if "CryptoInvest" in this._GenINFO[143]:
            temp = this._GenINFO[143]
            temp.CryptoInvest = round(this._GenINFO[143].CryptoInvest + -1)
            this._GenINFO[133] = round(this._GenINFO[133] + 1)
            if this._GenINFO[143].CryptoInvest <= 0:
                if "CryptoInvest" in this._GenINFO[143]:
                    deletei.CryptoInvest
        if "RetireInvest" in this._GenINFO[143]:
            temp = this._GenINFO[143]
            temp.RetireInvest = round(this._GenINFO[143].RetireInvest + -1)
            this._GenINFO[133] = round(this._GenINFO[133] + 2)
            if this._GenINFO[143].RetireInvest <= 0:
                if "RetireInvest" in this._GenINFO[143]:
                    deletei.RetireInvest
        if "NoApprove" in this._GenINFO[143]:
            temp = this._GenINFO[143]
            temp.NoApprove = round(this._GenINFO[143].NoApprove + -1)
            if this._GenINFO[143].NoApprove <= 0:
                if "NoApprove" in this._GenINFO[143]:
                    deletei.NoApprove
        if (this._GenINFO[131] + 1) % 5 == 0:
            if randomFloat() < 0.4 * this._GenINFO[134] / (this._GenINFO[134] + 20)
                and this._GenINFO[134] > 2:
                this._GenINFO[141] = 25
            else:
                while not (this._GenINFO[141] >= 5 and this._GenINFO[141] <= 11):
                    this._GenINFO[141] = randomInt(5, 11)
                if this._GenINFO[134] == 0:
                    this._GenINFO[141] = 12
                if this._GenINFO[133] == 0:
                    if this._GenINFO[143].BrokeDeath == 1:
                        if "BrokeDeath" in this._GenINFO[143]:
                            deletei.BrokeDeath
                        this._GenINFO[141] = 15
                    else:
                        this._GenINFO[143].BrokeDeath = 1
                        this._GenINFO[141] = 14
                elif this._GenINFO[143].TimmyRejections >= 3:
                    if "TimmyRejections" in this._GenINFO[143]:
                        deletei.TimmyRejections
                    this._GenINFO[141] = 13
        else:
            if "ScareLegal" in this._GenINFO[143]:
                this._GenINFO[134] = max(0, round(this._GenINFO[134] + -1))
            if "BeanLoan" in this._GenINFO[143] and randomFloat() < 0.15:
                this._GenINFO[141] = randomInt(27, 29)
            while this._GenINFO[141] >= 5
                and this._GenINFO[141] <= 15
                or this._GenINFO[141] == 72
                and this._GenINFO[132] > 1
                or this._GenINFO[141] >= 81
                and this._GenINFO[141] <= 84
                and this._GenINFO[141] != round(81 + this._GenINFO[143].TimmyIceCream)
                or this._GenINFO[141] == 75
                and "PoppyLoan" in this._GenINFO[143]
                or this._GenINFO[141] == 86
                and this._GenINFO[143].RupieMagicz < 3
                or this._GenINFO[141] == 85
                and "noDismissDeath" in this._GenINFO[143]
                or this._GenINFO[141] == 25
                or this._GenINFO[141] == 61
                or this._GenINFO[141] == 63
                and "NoApprove" in this._GenINFO[143]
                or this._GenINFO[141] == 62
                and "HandLaw" in this._GenINFO[143]
                or this._GenINFO[141] == 59
                and "ScareLegal" not in this._GenINFO[143]
                or this._GenINFO[141] == 55
                and "ChestMag" in this._GenINFO[143]
                or this._GenINFO[141] == 53
                and "RetireInvest" in this._GenINFO[143]
                or this._GenINFO[141] == 50
                and "ScareLegal" in this._GenINFO[143]
                or this._GenINFO[141] == 43
                and "CryptoInvest" in this._GenINFO[143]
                or this._GenINFO[141] == 36
                and "TimeBizInvestT" in this._GenINFO[143]
                or this._GenINFO[141] == 26
                and "BeanLoan" in this._GenINFO[143]
                or this._GenINFO[141] == 29
                and "BeanDeal" in this._GenINFO[143]:
                this._GenINFO[141] = randomInt(0, round(len(CustomLists.HolesInfo[62])
                  - 1))
            if randomFloat() < 0.4
                and this._GenINFO[131] > 3
                and (this._GenINFO[131] + 1) % 5 == 1:
                this._GenINFO[141] = randomInt(21, 22)
            if "ChestMag" in this._GenINFO[143]:
                temp = this._GenINFO[143]
                temp.ChestMag = round(this._GenINFO[143].ChestMag + -1)
                this._DT2 = "21,22,33,37,39,52"
                this._GenINFO[141] = this._DT2.split(",")[randomInt(0, round(len(this._DT2.split(","))
                  - 1))]
                if this._GenINFO[143].ChestMag <= 0:
                    if "ChestMag" in this._GenINFO[143]:
                        deletei.ChestMag
            elif "DrinksHad" in this._GenINFO[143]
                and this._GenINFO[143].DrinksHad >= 3:
                this._GenINFO[141] = 61
                if "DrinksHad" in this._GenINFO[143]:
                    deletei.DrinksHad
        if HolesInfo_entry.split("|")[0] == 2:
            if "StudentLoanInvest" in this._GenINFO[143]:
                this._GenINFO[133] = round(this._GenINFO[133]
                  + 2 * this._GenINFO[143].StudentLoanInvest)
                if "StudentLoanInvest" in this._GenINFO[143]:
                    deletei.StudentLoanInvest
            if "lifeInsurance" in this._GenINFO[143]:
                this._GenINFO[132] = 1
                this._GenINFO[133] = 1
                this._GenINFO[134] = 1
                if "lifeInsurance" in this._GenINFO[143]:
                    deletei.lifeInsurance
        if HolesInfo_entry.split("|")[0] == 7 and "BeanLoan" in this._GenINFO[143]:
            this._GenINFO[133] = round(this._GenINFO[133] + this._GenINFO[143].BeanLoan)
            if "BeanLoan" in this._GenINFO[143]:
                deletei.BeanLoan
        if HolesInfo_entry.split("|")[0] == 6:
            if "ScripticusLoan" in this._GenINFO[143]:
                this._GenINFO[133] = ceil(this._GenINFO[133]
                  + 1.25 * this._GenINFO[143].ScripticusLoan)
                if "ScripticusLoan" in this._GenINFO[143]:
                    deletei.ScripticusLoan
            if "PoppyLoan" in this._GenINFO[143]:
                this._GenINFO[133] = ceil(this._GenINFO[133]
                  + 1.35 * this._GenINFO[143].PoppyLoan)
                if "PoppyLoan" in this._GenINFO[143]:
                    deletei.PoppyLoan
        if HolesInfo_entry.split("|")[0] == 1 and "HandLaw" in this._GenINFO[143]:
            this._GenINFO[133] = ceil(this._GenINFO[133] + 4)
            this._GenINFO[134] = ceil(this._GenINFO[134] + -2)
        if HolesInfo_entry.split("|")[0] == 5
            and "HaveMoreCoinsOrLoseHP" in this._GenINFO[143]:
            if this._GenINFO[133] < this._GenINFO[143].HaveMoreCoinsOrLoseHP:
                this._GenINFO[132] = round(this._GenINFO[132] + -1)
            if "HaveMoreCoinsOrLoseHP" in this._GenINFO[143]:
                deletei.HaveMoreCoinsOrLoseHP
        if HolesInfo_entry.split("|")[0] == 15
            and "popularityExample" in this._GenINFO[143]:
            this._GenINFO[134] += round(1.6 * this._GenINFO[143].popularityExample)
            if "popularityExample" in this._GenINFO[143]:
                deletei.popularityExample
        runLater(1500, this.actor):
            if this._GenINFO[139] == 0.05:
                this._GenINFO[139] = 0.1
        if this._UIinventory15On[51][6] == 1:
            removeImage(this._UIinventory15[51][6])
        this._UIinventory15[51][6] = addImgInst("HoleJusticePpl"
          + HolesInfo_entry.split("|")[0]
          + ".png")
        attachImageToActor(
            this._UIinventory15[51][6],
            save.OriginPixelActor[7], 900,
            floor(225 - this._UIinventory15[51][6].get_height() / Engine.SCALE), 1
        )
        this._UIinventory15On[51][6] = 1
        GrowImgInstREAL(this._UIinventory15[51][6], 1, 1, 1, "OriginBotCenter")
        this._UIinventory15[51][6].set_alpha(0)
        fadeImageTo(this._UIinventory15[51][6], 1, 0.6, Easing.quadOut)
        moveImageBy(this._UIinventory15[51][6], -80, 0, 1.1, Easing.linear)
        AdjustImgInst("width", this._UIinventory15[51][6], 300)
        AdjustImgInst("height", this._UIinventory15[51][6], 300)
        runLater(1200, this.actor) given i:
            if this._UIinventory15On[51][3] == 1:
                removeImage(this._UIinventory15[51][3])
                this._UIinventory15[51][3] = addImgInst("HoleJusticeChoice0.png")
            if this._UIinventory15On[51][4] == 1:
                removeImage(this._UIinventory15[51][4])
                this._UIinventory15[51][4] = addImgInst("HoleJusticeChoice1.png")
            if this._UIinventory15On[51][5] == 1:
                removeImage(this._UIinventory15[51][5])
                this._UIinventory15[51][5] = addImgInst("HoleJusticeChoice2.png")
            if this._GenINFO[135] >= 1:
                for index3 in range(3):
                    attachImageToActor(
                        this._UIinventory15[51][round(3 + index3)],
                        save.OriginPixelActor[7], 505, round(127 + 42 * index3), 1
                    )
                    GrowImgInstREAL(this._UIinventory15[51][round(3
                      + index3)], 1, 1, 1, "OriginCentered")
                    this._UIinventory15On[51][round(3 + index3)] = 1
                    this._UIinventory15[51][round(3 + index3)].set_alpha(0)
                    fadeImageTo(this._UIinventory15[51][round(3 + index3)], 1, 0.4
                      * (index3 + 1), Easing.expoIn)
            else:
                for index4 in range(2):
                    attachImageToActor(
                        this._UIinventory15[51][round(3 + index4)],
                        save.OriginPixelActor[7], 505, round(150 + 45 * index4), 1
                    )
                    GrowImgInstREAL(this._UIinventory15[51][round(3
                      + index4)], 1, 1, 1, "OriginCentered")
                    this._UIinventory15On[51][round(3 + index4)] = 1
                    this._UIinventory15[51][round(3 + index4)].set_alpha(0)
                    fadeImageTo(this._UIinventory15[51][round(3 + index4)], 1, 0.5
                      * (index4 + 1), Easing.expoIn)
        if this._UIinventory15On[51][2] == 1:
            removeImage(this._UIinventory15[51][2])
        this._UIinventory15[51][2] = addImgInst("HoleJusticeGavel.png")
        attachImageToActor(
            this._UIinventory15[51][2],
            save.OriginPixelActor[7], 251, 115, 1
        )
        this._UIinventory15On[51][2] = 1
        GrowImgInstREAL(this._UIinventory15[51][2], 1, 1, 1, "OriginLeftMidCenter")
        i = 0
        while i < 30:
            r = [i++]
            if this._UIinventory15On[51][round(14 + r[0])] == 1:
                removeImage(this._UIinventory15[51][round(14 + r[0])])
            runLater(70 * r[0], this.actor) with i = r:
                this._UIinventory15[51][round(14
                  + i[0])] = addImgInst(str(RunCodeOfType("Justice_EnemyName")).charAt(i[0])
                  + "_w.png")
                attachImageToActor(
                    this._UIinventory15[51][round(14 + i[0])],
                    save.OriginPixelActor[7],
                    round(588 - 8.5 * (len(str(RunCodeOfType("Justice_EnemyName"))) - 1)
                      + 17 * i[0]), 15, 1
                )
                this._UIinventory15On[51][round(14 + i[0])] = 1
                this._UIinventory15[51][round(14 + i[0])].set_alpha(0)
                fadeImageTo(this._UIinventory15[51][round(14
                  + i[0])], 1, 1.3, Easing.quadOut)
                GrowImgInstREAL(this._UIinventory15[51][round(14
                  + i[0])], 1, 1, 1, "OriginCentered")
                AdjustImgInst("width", this._UIinventory15[51][round(14 + i[0])], 300)
                AdjustImgInst("height", this._UIinventory15[51][round(14 + i[0])], 300)
                GrowImgInstREAL(this._UIinventory15[51][round(14
                  + i[0])], 200, 200, 0.5, "none")
                moveImageTo(
                    this._UIinventory15[51][round(14 + i[0])],
                    round(588 - 8.5 * (len(str(RunCodeOfType("Justice_EnemyName"))) - 1)
                      + 17 * i[0]), 35, 0.6, Easing.quadOut
                )
    if "f2" == this._TRIGGEREDtext:
        for o in range(43):
            if this._UIinventory15On[51][o + 1] == 1:
                fadeImageTo(this._UIinventory15[51][o + 1], 0, 0.8, Easing.linear)
        for o in range(len(this._UIinventory15[52])):
            fadeImageTo(this._UIinventory15[52][o], 0, 0.8, Easing.linear)
    if "f3" == this._TRIGGEREDtext:
        this._GenINFO[138][0] = -1
        this._GenINFO[138][1] = -1
        this._DN1 = -1
        this._GenINFO[138][2] = -1
        for o in range(3):
            while this._DN1 == this._GenINFO[138][0]
                or this._DN1 == this._GenINFO[138][1]
                or this._DN1 == this._GenINFO[138][2]:
                this._DN1 = randomInt(0, floor(min(9, 2
                  + (min(1, this._GenINFO[131] / 11) + (min(3, this._GenINFO[131] / 16) + min(3, floor(pow(randomFloat(), 2) * this._GenINFO[131] / 25)))))))
            this._GenINFO[138][o] = this._DN1
            this._GenINFO[138][o + 3] = floor(max(1, (1
              + this._GenINFO[131] / 13 + 4
              * randomFloat()) * this._GenINFO[137]))
            this._GenINFO[138][o + 3] = floor(this._GenINFO[138][o
              + 3] * Holes("AllMonuments_BonusLVs", 0, 0))
            if o == 0
                and randomFloat() < Holes("Justice_OpalRewardChanceDEC", 0, 0) * pow(0.5, this._GenINFO[136][10]):
                this._GenINFO[138][o] = 10
                this._GenINFO[138][o + 3] = 1
            if randomFloat() < Holes("Justice_BlueChestChanceDEC", 0, 0):
                this._GenINFO[138][o + 6] = 1
                this._GenINFO[138][o + 3] = round(2 * this._GenINFO[138][o + 3])
            else:
                this._GenINFO[138][o + 6] = 0
        if this._UIinventory15On[51][13] == 0:
            attachImageToActor(
                this._UIinventory15[51][13],
                save.OriginPixelActor[7], 233, 22, 1
            )
            this._UIinventory15On[51][13] = 1
        for o in range(3):
            attachImageToActor(
                this._UIinventory15[51][round(7 + o)],
                save.OriginPixelActor[7], round(327 + 103 * o), 154, 1
            )
            this._UIinventory15On[51][round(7 + o)] = 1
            if this._UIinventory15On[51][round(10 + o)] == 1:
                removeImage(this._UIinventory15[51][round(10 + o)])
                this._UIinventory15On[51][round(10 + o)] = 0
            this._UIinventory15[51][round(10 + o)] = addImgInst("HoleBraveryChest.png")
            if this._GenINFO[138][o + 6] == 1:
                this._UIinventory15[51][round(10
                  + o)] = addImgInst("HoleBraveryChestB.png")
            GrowImgInstREAL(this._UIinventory15[51][round(10
              + o)], 1, 1, 1, "OriginCentered")
        for o in range(3):
            if this._UIinventory15On[51][round(10 + o)] == 0:
                attachImageToActor(
                    this._UIinventory15[51][round(10 + o)],
                    save.OriginPixelActor[7], round(340 + 103 * o), 146, 1
                )
            this._UIinventory15[51][round(10 + o)].set_alpha(1)
            this._UIinventory15On[51][round(10 + o)] = 1
            AdjustImgInst("width", this._UIinventory15[51][round(10 + o)], 0)
            AdjustImgInst("height", this._UIinventory15[51][round(10 + o)], 0)
            GrowImgInstREAL(this._UIinventory15[51][round(10
              + o)], 95, 95, 1, "Bounce Out")
            this._UIinventory15[51][round(10 + o)].set_rotation(90)
            spinImageTo(this._UIinventory15[51][round(10 + o)], 360, 1, Easing.expoOut)
        if this._UIinventory15On[51][44] == 0:
            attachImageToActor(
                this._UIinventory15[51][44],
                save.OriginPixelActor[7], 388, 23, 1
            )
            GrowImgInstREAL(this._UIinventory15[51][44], 1, 1, 1, "OriginCentered")
            this._UIinventory15[51][44].set_alpha(1)
            this._UIinventory15On[51][44] = 1
            AdjustImgInst("width", this._UIinventory15[51][44], 0)
            AdjustImgInst("height", this._UIinventory15[51][44], 0)
            GrowImgInstREAL(this._UIinventory15[51][44], 100, 100, 2.5, "Bounce Out")
    if "f4" == this._TRIGGEREDtext:
        for o in range(45):
            if this._UIinventory15On[51][o] == 1:
                fadeImageTo(this._UIinventory15[51][o], 0, 0.8, Easing.linear)
        for o in range(len(this._UIinventory15[52])):
            fadeImageTo(this._UIinventory15[52][o], 0, 0.8, Easing.linear)
        runLater(1000, this.actor) given t:
            for n in range(len(this._UIinventory15[51])):
                if this._UIinventory15On[51][n] == 1:
                    removeImage(this._UIinventory15[51][n])
            for n in range(len(this._UIinventory15[52])):
                removeImage(this._UIinventory15[52][n])
            for n in range(10):
                if this._GenINFO[136][n] > 0:
                    save.Holes[15][round(n + 10)] += this._GenINFO[136][round(n)]
            t = 0
            i = floor(this._GenINFO[136][10])
            while t < i:
                n = [t++]
                runLater(1000 * (1 + 0.2 * n[0]), this.actor) with t = n given i:
                    save.Holes[7][9] = round(save.Holes[7][9] + 1)
                    this._DN1 = Holes("createOpal", round((480
                      - 51.5 * (this._GenINFO[136][10] - 1))
                      + 103 * t[0]), 152)
            runLater(500, this.actor) given t:
                this._GenINFO[143]["NoRewards!"] = 1
                for i in range(11):
                    if this._GenINFO[136][i] > 0:
                        if "NoRewards!" in this._GenINFO[143]:
                            deletei["NoRewards!"]
                if "NoRewards!" in this._GenINFO[143]:
                    this._GenINFO[75] = "So_uh..._I_guess_I_should've_saved_at_least_SOMETHING_for_retirement_eh?_Maybe_next_time..."
                else:
                    this._GenINFO[75] = "Well_that_was_stressful!_It_wasn't_an_easy_life_I_had,_but_it_was_the_one_I_chose..._so_at_least_I_can_rest_easy_knowing_it_was_MY_life!"
                t = 0
                while t < len(str(this._GenINFO[75])):
                    i = [t++]
                    runLater(30 * i[0], this.actor) with t = i:
                        if len(str(this._GenINFO[74])) == t[0]:
                            this._GenINFO[74] = str(this._GenINFO[74])
                              + str(this._GenINFO[75]).charAt(t[0])
            this._GenINFO[55] = 0
            this._GenINFO[139] = 0
if "j" in this._TRIGGEREDtext:
    this._DT1 = "28,4,22,19,15,25,13,10,6,16"
    this._DT3 = "9,13,3,9,5,4,9,9,17,11"
    this._DN2 = 999
    this._DN3 = 0
    this._DL1 = []
    for o in range(19):
        if str(round(18 - o)) in this._GenINFO[176]:
            s = 0
            r = this._GenINFO[176][str(round(18 - o))]
            while s < len(r):
                temp = r[s]
                s += 1
                this._DL1.push(this._UIinventory15[64].indexOf(temp))
    i = 0
    s = len(this._DL1)
    while i < s:
        o = i++
        this._DRI = this._DL1[o]
        if this._UIinventory15On[64][floor(this._DRI)] == 1:
            this._DN1 = Jars_entry2
            if this._GenINFO[186] == this._DRI
                or IsXYmouseWithinBounds(Jars_entry3 - 17 * Jars_entry2 + this._DT3.split(",")[entry_entry] * (1 + Jars_entry2 / 2), Jars_entry3 + (67 + 17 * Jars_entry2) - this._DT3.split(",")[entry_entry] * (1 + Jars_entry2 / 2), Jars_entry4 + 72 - (72 - this._DT1.split(",")[entry_entry]) * (1 + Jars_entry2 / 2), Jars_entry4 + 72) == 1:
                save.BlockMovement = 2
                this._DT1 = "0,0;10,0;34,0;8,46"
                this._DT2 = "9,37;32,18;55,30;41,61"
                for i in range(4):
                    this._UIinventory15[65] = getExternalImage("HoleJar"
                      + Jars_entry5 + ".png").clone()
                    clearImageUsingMask(
                        this._UIinventory15[65],
                        getExternalImage("HoleJarMask" + i + ".png"), 0, 0
                    )
                    this._DL2 = []
                    this._DL2.push(imginstACTOR(this._UIinventory15[65]))
                    this._DL2.push(randomFloatBetween(3, 5))
                    this._DL2.push(randomInt(-5, 5))
                    this._DL2.push(randomInt(-14, -2))
                    this._DL2.push(round(Jars_entry3
                      - Jars_entry2 / 8 * 67 + str(this._DT1.split(";")[i]).split(",")[0]
                      * (Jars_entry2 / 2)))
                    this._DL2.push(round(Holes("JarPosition", 2, 0)
                      + Jars_entry4 - Jars_entry2
                      / 3 * 71 + str(this._DT1.split(";")[i]).split(",")[1]
                      * (Jars_entry2 / 2)))
                    this._DL2.push(0)
                    this._GenINFO[177].push(this._DL2)
                    setOriginForImage(this._DL2[0], round(str(this._DT2.split(";")[i]).split(",")[0]
                      / Engine.SCALE), round(str(this._DT2.split(";")[i]).split(",")[1]
                      / Engine.SCALE))
                    attachImageToActor(
                        this._DL2[0],
                        save.OriginPixelActor[6], floor(this._DL2[4]), floor(this._DL2[5]), 1
                    )
                    AdjustImgInst("width", this._DL2[0], round(100 + 50 * Jars_entry2))
                    AdjustImgInst("height", this._DL2[0], round(100 + 50 * Jars_entry2))
                    spinImageBy(this._DL2[0], 180
                      * randomInt(4, 8) * pow(-1, randomInt(1, 2)), 5, Easing.linear)
                    fadeImageTo(this._DL2[0], 0, this._DL2[1] / 3, Easing.expoInOut)
                if Jars_entry5 in (0, 3, 5, 6, 8, 9):
                    i = 0
                    while i < floor(1 + (Holes("JarRupieExtraChance", 0, 0) + randomFloat())):
                        i += 1
                        this._DN4 = Holes("JarRupieTypeGiven", Jars_entry5, 0)
                        if this._DN4 == 11:
                            save.Holes[11][39] += Holes("JarRupieValue", 0, 0)
                              * pow(10, Jars_entry2)
                        elif this._DN4 == 10:
                            save.Holes[11][38] += Holes("JarRupieValue", 0, 0)
                              * pow(10, Jars_entry2)
                        else:
                            save.Holes[9][round(20
                              + this._DN4)] += Holes("JarRupieValue", 0, 0)
                              * pow(10, Jars_entry2)
                        this._DL2 = []
                        this._DL2.push(addImgInst("HoleJarR" + this._DN4 + ".png"))
                        this._DL2.push(10)
                        this._DL2.push(0)
                        this._DL2.push(-46)
                        this._DL2.push(round(randomInt(-20, 20) + (33 + Jars_entry3)))
                        this._DN1 = randomInt(-20, 20)
                        this._DL2.push(round(this._DN1
                          + (Holes("JarPosition", 2, 0) + (45 + Jars_entry4))))
                        this._DL2.push(1)
                        this._DL2[1] -= this._DN1 / 250
                        this._DL2[2] = (480 - this._DL2[4]) / 20
                        this._GenINFO[177].push(this._DL2)
                        attachImageToActor(
                            this._DL2[0],
                            save.OriginPixelActor[6], floor(this._DL2[4]), floor(this._DL2[5]), 1
                        )
                        GrowImgInstREAL(this._DL2[0], 0, 0, 0, "OriginCentered")
                        AdjustImgInst("width", this._DL2[0], round(100
                          + 50 * Jars_entry2))
                        AdjustImgInst("height", this._DL2[0], round(100
                          + 50 * Jars_entry2))
                        spinImageBy(this._DL2[0], 180
                          * randomInt(4, 8) * pow(-1, randomInt(1, 2)), 5, Easing.linear)
                    save.Holes[11][60] = 0
                if Jars_entry5 == 1
                    and Jars_entry6 < Holes("JarOpalChance", 0, 0) * pow(10, Jars_entry2):
                    save.Holes[7][10] = round(save.Holes[7][10] + 1)
                    this._DN1 = Holes(
                        "createOpal",
                        getMouseX(),
                        getMouseY()
                    )
                    startShakingScreen(0.01, 0.4)
                if Jars_entry5 == 2
                    and Jars_entry6 < Holes("JarNewCollectibleChance", 0, 0) * pow(10, Jars_entry2):
                    this._DL1 = []
                    if Holes("JarExtraUI", 2, 0) == 1:
                        for index5 in range(40):
                            if save.Holes[24][index5] == 0:
                                this._DL1.push(index5)
                    else:
                        for index6 in range(16):
                            if save.Holes[24][index6] == 0:
                                this._DL1.push(index6)
                    if len(this._DL1) > 0:
                        this._DN1 = this._DL1[randomInt(0, round(len(this._DL1) - 1))]
                        if save.Holes[24][0] == 0:
                            this._DN1 = 0
                        save.Holes[24][floor(this._DN1)] = 1
                        this._DL2 = []
                        this._DL2.push(addImgInst("HoleJarC" + this._DN1 + ".png"))
                        this._DL2.push(4.6)
                        this._DL2.push(0)
                        this._DL2.push(-20)
                        this._DL2.push(33 + Jars_entry3)
                        this._DL2.push(Holes("JarPosition", 2, 0) + (45 + Jars_entry4))
                        this._DL2.push(2)
                        this._GenINFO[177].push(this._DL2)
                        attachImageToActor(
                            this._DL2[0],
                            save.OriginPixelActor[6], floor(this._DL2[4]), floor(this._DL2[5]), 1
                        )
                        GrowImgInstREAL(this._DL2[0], 0, 0, 0, "OriginCentered")
                        AdjustImgInst("width", this._DL2[0], 300)
                        AdjustImgInst("height", this._DL2[0], 300)
                        startShakingScreen(0.005, 2.7)
                if Jars_entry5 == 4
                    and Jars_entry6 < Holes("JarEnchantChance", 0, 0) * pow(10, Jars_entry2):
                    this._DL1 = []
                    if Holes("JarExtraUI", 2, 0) == 1:
                        for index7 in range(40):
                            if save.Holes[24][index7] >= 1:
                                this._DL1.push(index7)
                    else:
                        for index8 in range(16):
                            if save.Holes[24][index8] >= 1:
                                this._DL1.push(index8)
                    if len(this._DL1) > 0:
                        this._DN1 = this._DL1[randomInt(0, round(len(this._DL1) - 1))]
                        if Holes("StudyBolaiaBonuses", 10, 99) == 1
                            and save.Holes[11][62] >= 0
                            and save.Holes[24][floor(save.Holes[11][62])] >= 1
                            and randomFloat() < 5 / (len(this._DL1) + 3):
                            this._DN1 = save.Holes[11][62]
                        save.Holes[24][floor(this._DN1)] = round(save.Holes[24][floor(this._DN1)]
                          + 1)
                        this._DL2 = []
                        this._DL2.push(addImgInst("HoleJarC" + this._DN1 + ".png"))
                        this._DL2.push(4.6)
                        this._DL2.push(0)
                        this._DL2.push(-20)
                        this._DL2.push(33 + Jars_entry3)
                        this._DL2.push(Holes("JarPosition", 2, 0) + (45 + Jars_entry4))
                        this._DL2.push(3)
                        this._GenINFO[177].push(this._DL2)
                        attachImageToActor(
                            this._DL2[0],
                            save.OriginPixelActor[6], floor(this._DL2[4]), floor(this._DL2[5]), 1
                        )
                        GrowImgInstREAL(this._DL2[0], 0, 0, 0, "OriginCentered")
                        AdjustImgInst("width", this._DL2[0], 200)
                        AdjustImgInst("height", this._DL2[0], 200)
                        spinImageBy(this._DL2[0], 3600, 3, Easing.expoOut)
                        GrowImgInstREAL(this._DL2[0], 0, 0, 3.5, "Strong In")
                        startShakingScreen(0.002, 1.9)
                if Jars_entry5 == 7:
                    if save.Holes[11][60] < 100 * pow(3, Jars_entry2):
                        save.Holes[11][60] = 100 * pow(3, Jars_entry2)
                    else:
                        save.Holes[11][60] += 10
                if Holes("B_UPG", 74, 5) >= 1:
                    save.Holes[11][round(40 + Jars_entry5)] += pow(10, Jars_entry2)
                removeImage(this._UIinventory15[64][floor(this._DRI)])
                this._UIinventory15[64].splice(floor(this._DRI), 1)
                this._UIinventory15On[64].splice(floor(this._DRI), 1)
                save.Jars.splice(
                    floor(this._DRI), 1
                )
                this._GenINFO[186] = -1
                break
if "i" in this._TRIGGEREDtext
    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 10
    and save.CurrentMap == 216:
    this._DM1 = new StringMap()
    if len(this._UIinventory15[64]) == 0:
        for index9 in range(120):
            this._UIinventory15[64].push("Nah")
            this._UIinventory15On[64].push(0)
    s = len(save.Jars)
    for o in range(s):
        this._DRI = o
        if this._UIinventory15On[64][o] == 0:
            this._UIinventory15[64][o] = addImgInst("HoleJar" + Jars_entry5 + ".png")
            this._UIinventory15On[64][o] = 1
            this._DN2 = Jars_entry3
            this._DN3 = Jars_entry4
            attachImageToActor(
                this._UIinventory15[64][o],
                save.OriginPixelActor[6], floor(this._DN2),
                round(Holes("JarPosition", 2, 0) + this._DN3), 1
            )
            GrowImgInstREAL(this._UIinventory15[64][o], 0, 0, 0, "OriginBotCenter")
            AdjustImgInst("width", this._UIinventory15[64][o], round(100
              + 50 * Jars_entry2))
            AdjustImgInst("height", this._UIinventory15[64][o], round(100
              + 50 * Jars_entry2))
            this._UIinventory15[64][o].set_alpha(0)
            fadeImageTo(this._UIinventory15[64][o], 1, 0.4, Easing.linear)
            if str(round(this._DN3 - 312)) not in this._DM1:
                temp = this._DM1
                temp[str(round(this._DN3 - 312))] = []
        else:
            this._DN3 = Jars_entry4
            if str(round(this._DN3 - 312)) not in this._DM1:
                this._DM1[str(round(this._DN3 - 312))] = []
        this._DM1[str(round(this._DN3 - 312))].push(this._UIinventory15[64][o])
    for o in range(19):
        if str(round(18 - o)) in this._DM1:
            s = 0
            r = this._DM1[str(round(18 - o))]
            while s < len(r):
                temp = r[s]
                s += 1
                setOrderForImage(
                    temp,
                    getOrderForImage(this._UIinventory15[30]) + 1
                )
    this._GenINFO[176] = this._DM1
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `GrowImgInst`, `GrowImgInstREAL`, `Holes`, `IsXYmouseWithinBounds`, `RunCodeOfType`, `Trigg`, `_customEvent_CavernStuffz3`, `addImgInst`, `charAt`, `clone`, `get_height`, `imginstACTOR`, `indexOf`, `push`, `set_alpha`, `set_rotation`, `splice`, `split`  
**Reads:** `AFKtarget`, `BlockMovement`, `CurrentMap`, `CustomLists`, `GetPlayersUsernames`, `Holes`, `Jars`, `MenuType2`, `OriginPixelActor`, `UserInfo`  

### _customEvent_CavernStuffz3

**Tables:** `HoleFountUPG[*]`, `HoleFountUPG[*][*]`, `HoleFountUPG[*][*][2]`, `HoleFountUPG[*][*][3]`, `HolesInfo[66][*]`, `HolesInfo[72][*]`, `HolesInfo[73][*]`, `SlabItemSort`, `SlabItemSort[*]`

```python
Cards_entry2 = save.Cards[1][floor(this._DN1)]
entry_entry = str(Cards_entry2)
if "a" == this._TRIGGEREDtext
    and save.Holes[18][floor(2 * save.Holes[11][19])] >= Holes("BellEXPreq", save.Holes[11][19], 0):
    save.Holes[18][floor(2 * save.Holes[11][19])] -= Holes("BellEXPreq", save.Holes[11][19], 0)
    if save.Holes[11][19] != 2:
        save.Holes[18][floor(2 * save.Holes[11][19] + 1)] += 1
    this._GenINFO[211] = 0
    if save.Holes[11][19] == 0:
        this._DN1 = randomInt(0, 3)
        if Holes("CavernsOwned", 0, 0) >= 11:
            this._DN1 = randomInt(0, 5)
        if Holes("CavernsOwned", 0, 0) >= 16:
            this._DN1 = randomInt(0, 6)
        this._DN2 = save.Holes[17][floor(this._DN1)]
        save.Holes[17][floor(this._DN1)] = round(save.Holes[17][floor(this._DN1)]
          + floor(1 + (Holes("RingExtraLVdec", 0, 0) + randomFloat())))
        if round(save.Holes[18][1]) % 20 == 19:
            save.Holes[17][floor(this._DN1)] = round(save.Holes[17][floor(this._DN1)]
              + Holes("StudyBolaiaBonuses", 4, 0))
        if randomFloat() < 0.25 and Holes("B_UPG", 86, 1) == 1:
            this._DN2 = save.Holes[17][floor(this._DN1)] - this._DN2
            if this._DN2 > 0:
                save.Holes[17][floor(this._DN1)] = round(save.Holes[17][floor(this._DN1)]
                  + this._DN2)
        startShakingScreen(0.01, 0.4)
        this._UIinventory15[43][floor(this._DN1)].set_alpha(1)
        for index in range(20):
            if this._UIinventory15On[44][0] == 1:
                removeImage(this._UIinventory15[44][index])
            attachImageToActor(this._UIinventory15[44][index], this.actor, round(127
              * floor(this._DN1 / 2) + 187
              * floor(this._DN1 / 6) + 7)
              + randomInt(5, 119), round(181
              + 64 * (this._DN1 - 2 * floor(this._DN1 / 2)))
              + randomInt(5, 59), 1)
            this._DN2 = randomInt(1, 3)
            GrowImgInstREAL(this._UIinventory15[44][index], 100
              * this._DN2, 100 * this._DN2, 1, "none")
            this._UIinventory15[44][index].set_alpha(1)
            fadeImageTo(this._UIinventory15[44][index], 0, randomFloatBetween(1.5, 2), Easing.linear)
            moveImageBy(this._UIinventory15[44][index], randomInt(-20, 20), randomInt(-20, 20), 2, Easing.expoOut)
            this._UIinventory15On[44][index] = 1
    if save.Holes[11][19] == 1:
        save.Holes[7][4] = round(save.Holes[7][4] + 1)
        this._DN1 = Holes("createOpal", 480, 275)
        startShakingScreen(0.01, 0.4)
    if save.Holes[11][19] == 2:
        if randomFloat() <= Holes("BellMethodsNewODDS", 0, 0):
            save.Holes[18][5] += 1
            save.Holes[11][31] = 0
        else:
            save.Holes[11][31] = round(save.Holes[11][31] + 1)
    if save.Holes[11][19] == 3:
        save.Holes[18][0] = 0
        save.Holes[18][1] = 0
        save.Holes[17][0] = 0
        save.Holes[17][1] = 0
        save.Holes[17][2] = 0
        save.Holes[17][3] = 0
        save.Holes[17][4] = 0
        save.Holes[17][5] = 0
        save.Holes[17][6] = 0
        save.Holes[17][7] = 0
        save.Holes[17][8] = 0
        save.Holes[17][9] = 0
        save.Holes[17][10] = 0
        save.Holes[17][11] = 0
    this._UIinventory15[42][4].set_rotation(45)
    spinImageTo(this._UIinventory15[42][4], 0, 1.5, Easing.elasticOut)
    GrowImgInstREAL(
        this._UIinventory15[42][2], 100, 100
        * min(
            save.Holes[18][floor(2 * save.Holes[11][19])]
            / Holes(
                "BellEXPreq",
                save.Holes[11][19], 0
            ), 1
        ), 1.8, "Normal Out"
    )
    this._GenINFO[101] = 250
    PlaySound(
        "Bell_"
        + save.Holes[11][19]
    )
if "b" in this._TRIGGEREDtext:
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17:
        this._UIinventory15[42].push(addImgInst("HoleCoveBG.png"))
        this._UIinventory15On[42].push(1)
        attachImageToActor(this._UIinventory15[42][0], this.actor, 4, 2, 1)
        for index2 in range(12):
            this._UIinventory15[43].push(addImgInst("HoleGshape" + index2 + "_x1.png"))
            this._UIinventory15On[43].push(1)
            attachImageToActor(this._UIinventory15[43][index2], this.actor, round(35
              + 152 * (index2 - 6 * floor(index2 / 6))), 213, 1)
            this._UIinventory15[43][index2].set_alpha(0)
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 14:
        this._GenINFO[182] = -1
        this._UIinventory15[42].push(addImgInst("HoleTempleBG.png"))
        this._UIinventory15On[42].push(1)
        this._UIinventory15[42].push(addImgInst("HoleTempleBGb.png"))
        this._UIinventory15On[42].push(1)
        attachImageToActor(this._UIinventory15[42][0], this.actor, 286, 1, 1)
        attachImageToActor(this._UIinventory15[42][1], this.actor, 152, 86, 1)
        for index3 in range(90):
            this._UIinventory15[43].push(addImgInst("HoleTempleSpark.png"))
            this._UIinventory15On[43].push(1)
            attachImageToActor(this._UIinventory15[43][index3], this.actor, 355
              + (randomInt(-18, 18) + 124 * floor(index3 / 30)), 148, 1)
            this._DN1 = randomInt(2, 8)
            GrowImgInstREAL(this._UIinventory15[43][index3], 10
              * this._DN1, 10 * this._DN1, 0.01, "none")
            this._UIinventory15[43][index3].set_alpha(0)
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 13:
        if Holes("GambitPts", 777, 0) < 100:
            save.Holes[11][64] = 0
        this._GenINFO[188] = -1
        this._GenINFO[191] = -1
        if save.OptionsListAccount[352] == 0:
            save.OptionsListAccount[352] = 1
            DropSomething("Quest90", 1, 0, 0, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 1, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 2, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 3, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 4, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 5, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 6, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 7, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 8, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 9, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 10, 13, 0, 1, 480, 1)
            DropSomething("Quest90", 1, 0, 11, 13, 0, 1, 480, 1)
        this._UIinventory15[42].push(addImgInst("HoleGambitBG.png"))
        this._UIinventory15On[42].push(1)
        attachImageToActor(this._UIinventory15[42][0], this.actor, 13, 0, 1)
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 10:
        this._UIinventory15[42].push(addImgInst("HoleJarBG0.png"))
        this._UIinventory15On[42].push(0)
        this._UIinventory15[42].push(addImgInst("HoleJarBG1.png"))
        this._UIinventory15On[42].push(0)
        this._UIinventory15[42].push(addImgInst("HoleJarBG2.png"))
        this._UIinventory15On[42].push(0)
        this._UIinventory15[42].push(addImgInst("HoleHarpDark.png"))
        this._UIinventory15On[42].push(1)
        attachImageToActor(this._UIinventory15[42][3], this.actor, 0, 0, 1)
        this._UIinventory15[42][3].set_alpha(0)
        fadeImageTo(this._UIinventory15[42][3], 1, 0.3, Easing.linear)
        attachImageToActor(this._UIinventory15[42][0], this.actor, 2, 0, 1)
        this._UIinventory15On[42][0] = 1
        if Holes("JarExtraUI", 1, 0) == 1:
            attachImageToActor(this._UIinventory15[42][1], this.actor, 2, 106, 1)
            this._UIinventory15On[42][1] = 1
        if Holes("JarExtraUI", 2, 0) == 1:
            attachImageToActor(this._UIinventory15[42][2], this.actor, 610, 46, 1)
            this._UIinventory15On[42][2] = 1
        for n in range(floor(Holes("JarProductionSlots", 0, 0))):
            this._UIinventory15[43].push(addImgInst("PetTerritoryBar"
              + CustomLists.HolesInfo[66][floor(save.Holes[25][n])]
              + ".png"))
            attachImageToActor(this._UIinventory15[43][n], this.actor, 388, round(70
              + 57 * n), 1)
            this._UIinventory15On[43].push(1)
            this._GenINFO[181][n] = save.Holes[25][n]
            AdjustImgInst(
                "width", this._UIinventory15[43][n], 100
                * floor(
                    183
                    * min(
                        1,
                        save.Holes[25][round(n + 3)]
                        / ceil(Holes("JarProductionREQ", round(save.Holes[25][n]), 0))
                    )
                )
            )
        for n in range(40):
            this._UIinventory15[44].push(addImgInst("HoleJarC" + n + ".png"))
            this._UIinventory15On[44].push(0)
            if n < 16:
                if save.Holes[24][n] >= 1:
                    attachImageToActor(this._UIinventory15[44][n], this.actor, round(18
                      + 41 * (n - 8 * floor(n / 8))), round(110
                      + 41 * floor(n / 8)), 1)
                    this._UIinventory15On[44][n] = 1
            elif Holes("JarExtraUI", 2, 0) == 1 and save.Holes[24][n] >= 1:
                attachImageToActor(this._UIinventory15[44][n], this.actor, round(616
                  + 41 * (n - 8 * floor(n / 8))), round(66
                  + 41 * floor((n - 16) / 8)), 1)
                this._UIinventory15On[44][n] = 1
    if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 15:
        this._GenINFO[267] = -1
        this._UIinventory15[42].push(addImgInst("HoleFountainBG.png"))
        this._UIinventory15On[42].push(0)
        this._UIinventory15[42].push(addImgInst("HoleHarpDark.png"))
        this._UIinventory15On[42].push(1)
        this._UIinventory15[42].push(addImgInst("HoleFountainUpgDesc"
          + save.Holes[11][80] + ".png"))
        this._UIinventory15On[42].push(1)
        this._UIinventory15[42].push(addImgInst("HolePOI15_1.png"))
        this._UIinventory15On[42].push(1)
        this._UIinventory15[42].push(addImgInst("HolePOI15_2.png"))
        this._UIinventory15On[42].push(1)
        this._UIinventory15[42].push(addImgInst("HoleFountainUpgSel.png"))
        this._UIinventory15On[42].push(1)
        attachImageToActor(this._UIinventory15[42][1], this.actor, 0, 0, 1)
        this._UIinventory15[42][1].set_alpha(0)
        fadeImageTo(this._UIinventory15[42][1], 1, 0.3, Easing.linear)
        attachImageToActor(this._UIinventory15[42][0], this.actor, 0, 2, 1)
        this._UIinventory15On[42][0] = 1
        attachImageToActor(this._UIinventory15[42][2], this.actor, 800, 0, 1)
        this._UIinventory15On[42][2] = 1
        moveImageTo(this._UIinventory15[42][2], 765, 0, 0.5, Easing.expoOut)
        attachImageToActor(
            this._UIinventory15[42][3],
            save.OriginPixelActor[6], 340, 660, 1
        )
        this._UIinventory15On[42][3] = 1
        this._UIinventory15[42][3].set_alpha(0)
        attachImageToActor(
            this._UIinventory15[42][4],
            save.OriginPixelActor[6], 340, 660, 1
        )
        this._UIinventory15On[42][4] = 1
        this._UIinventory15[42][4].set_alpha(0)
        attachImageToActor(this._UIinventory15[42][5], this.actor, 0, 0, 1)
        this._UIinventory15On[42][5] = 1
        this._UIinventory15[42][5].set_alpha(0)
        for n in range(3):
            this._UIinventory15[42].push(addImgInst("HoleFountainBar" + n + ".png"))
            this._UIinventory15On[42].push(1)
            attachImageToActor(this._UIinventory15[42][round(6
              + n)], this.actor, round(552
              + 32 * n), 215, 1)
            this._UIinventory15On[42][round(6 + n)] = 1
            this._UIinventory15[42][round(6 + n)].set_alpha(0)
        for n in range(3):
            this._UIinventory15[42].push(addImgInst("HoleFountainBarF.png"))
            this._UIinventory15On[42].push(1)
            attachImageToActor(this._UIinventory15[42][round(9
              + n)], this.actor, round(557
              + 32 * n), 225, 1)
            this._UIinventory15On[42][round(9 + n)] = 1
            this._UIinventory15[42][round(9 + n)].set_alpha(0)
        this._TRIGGEREDtext = "Z"
if "Y" in this._TRIGGEREDtext
    and this._GenINFO[267] >= 0
    and Holes("CanWeAfford_FountainUPG", save.Holes[11][80], this._GenINFO[267]) == 1:
    save.Holes[9][round(30 + CustomLists.HoleFountUPG[floor(save.Holes[11][80])][floor(this._GenINFO[267])][3])] -= Holes2("Cost_FountainUPG", save.Holes[11][80], this._GenINFO[267])
    save.Holes[31][floor(save.Holes[11][80])][floor(this._GenINFO[267])] = round(save.Holes[31][floor(save.Holes[11][80])][floor(this._GenINFO[267])]
      + 1)
    if save.Holes[11][80] == 0
        and this._GenINFO[267] == 2
        and round(save.Holes[31][floor(save.Holes[11][80])][floor(this._GenINFO[267])]) == 1
        or round(save.Holes[31][floor(save.Holes[11][80])][floor(this._GenINFO[267])]) == 10:
        this._TRIGGEREDtext = "Z"
    this._DRI = Holes2("Fountain_BonTOT", -1, 0)
    if this._UIinventory15On[43][round(2 * this._GenINFO[267] + 1)] == 1:
        AdjustImgInst("width", this._UIinventory15[43][round(2
          * this._GenINFO[267] + 1)], 50)
        AdjustImgInst("height", this._UIinventory15[43][round(2
          * this._GenINFO[267] + 1)], 50)
        GrowImgInstREAL(this._UIinventory15[43][round(2
          * this._GenINFO[267] + 1)], 100, 100, 0.9, "Bounce Out")
if "Z" in this._TRIGGEREDtext:
    if this._UIinventory15On[42][2] == 1:
        removeImage(this._UIinventory15[42][2])
    this._UIinventory15[42][2] = addImgInst("HoleFountainUpgDesc"
      + save.Holes[11][80] + ".png")
    attachImageToActor(this._UIinventory15[42][2], this.actor, 800, 0, 1)
    moveImageTo(this._UIinventory15[42][2], 765, 0, 0.5, Easing.expoOut)
    this._UIinventory15On[42][2] = 1
    for n in range(len(this._UIinventory15[43])):
        if this._UIinventory15On[43][n] == 1:
            removeImage(this._UIinventory15[43][n])
    this._UIinventory15[43] = []
    this._UIinventory15On[43] = []
    this._DRI = 0
    for n in range(len(CustomLists.HoleFountUPG[floor(save.Holes[11][80])])):
        this._DRI = n
        this._DL1 = CustomLists.HoleFountUPG[floor(save.Holes[11][80])][n]
        this._UIinventory15[43].push(addImgInst("HoleFountainUpgBG"
          + save.Holes[11][80] + ".png"))
        GrowImgInstREAL(this._UIinventory15[43][round(2
          * this._DRI)], 1, 1, 1, "OriginCentered")
        attachImageToActor(this._UIinventory15[43][round(2
          * this._DRI)], this.actor, round(str(this._DL1[2]).split(",")[0]
          + -16), round(str(this._DL1[2]).split(",")[1]
          + -16), 1)
        this._UIinventory15On[43].push(1)
        this._UIinventory15[43].push(addImgInst("HoleFountainUpg"
          + save.Holes[11][80] + "temp"
          + n + ".png"))
        GrowImgInstREAL(this._UIinventory15[43][round(2
          * this._DRI + 1)], 1, 1, 1, "OriginCentered")
        attachImageToActor(this._UIinventory15[43][round(2
          * this._DRI + 1)], this.actor, round(str(this._DL1[2]).split(",")[0]
          + -5), round(str(this._DL1[2]).split(",")[1]
          + -5), 1)
        this._UIinventory15On[43].push(1)
        AdjustImgInst("width", this._UIinventory15[43][round(2 * this._DRI)], 70)
        AdjustImgInst("height", this._UIinventory15[43][round(2 * this._DRI)], 70)
        GrowImgInstREAL(this._UIinventory15[43][round(2
          * this._DRI)], 100, 100, 1.7, "Bounce Out")
        AdjustImgInst("width", this._UIinventory15[43][round(2 * this._DRI + 1)], 70)
        AdjustImgInst("height", this._UIinventory15[43][round(2 * this._DRI + 1)], 70)
        GrowImgInstREAL(this._UIinventory15[43][round(2
          * this._DRI + 1)], 100, 100, 1.7, "Bounce Out")
        if Holes2("Fountain_UpgUnlocked", save.Holes[11][80], n) == 0:
            this._UIinventory15[43][round(2 * this._DRI)].set_alpha(0)
            this._UIinventory15[43][round(2 * this._DRI + 1)].set_alpha(0)
if "c" in this._TRIGGEREDtext:
    this._DN3 = StringTools.replace(this._TRIGGEREDtext, "c", "")
    if this._GenINFO[202][floor(this._DN3)] >= 1000:
        if this._GenINFO[202][floor(this._DN3)] == 1000:
            AdjustImgInst("width", this._UIinventory15[67][floor(this._DN3)], 100)
            AdjustImgInst("width", this._UIinventory15[67][floor(this._DN3 + 44)], 0)
    else:
        this._GenINFO[202][floor(this._DN3)] = 1
        AdjustImgInst("width", this._UIinventory15[67][floor(this._DN3)], 100)
        AdjustImgInst("width", this._UIinventory15[67][floor(this._DN3 + 44)], 0)
if "f" in this._TRIGGEREDtext:
    if "f2" == this._TRIGGEREDtext:
        this._GenINFO[206] = 0
        for n in range(44):
            this._GenINFO[198][n] = -1
            this._GenINFO[202][n] = 0
        this._DL1 = []
        for n in range(round(min(44, 6 + 2 * this._GenINFO[196]) / 2)):
            this._DN1 = randomInt(1, round(len(save.Cards[1]) - 1))
            while Cards_entry2 not in CustomLists.SlabItemSort
                or CustomLists.SlabItemSort.indexOf(Cards_entry2) in this._DL1
                or "Dust" in entry_entry
                or "Tach" in entry_entry
                or "Island" in entry_entry
                or "Bone" in entry_entry
                or "Genetic" in entry_entry
                or "DungWe" in entry_entry
                or "DungRNG" in entry_entry
                or "Fish1D" == Cards_entry2
                or "Fish3D" == Cards_entry2
                or "Mother" in entry_entry:
                this._DN1 = randomInt(1, round(len(save.Cards[1]) - 1))
            this._DL1.push(CustomLists.SlabItemSort.indexOf(Cards_entry2))
            this._DL1.push(CustomLists.SlabItemSort.indexOf(Cards_entry2))
        for n in range(round(min(44, 6 + 2 * this._GenINFO[196]))):
            this._DN1 = if this._GenINFO[205] == 0
                then CustomLists.HolesInfo[73][n]
                else CustomLists.HolesInfo[72][n]
            this._DN2 = randomInt(0, round(len(this._DL1) - 1))
            this._GenINFO[197][floor(this._DN1)] = this._DL1[floor(this._DN2)]
            this._DL1.splice(floor(this._DN2), 1)
            this._GenINFO[198][floor(this._DN1)] = 0
        for n in range(44):
            if this._UIinventory15On[67][n] == 1:
                removeImage(this._UIinventory15[67][n])
            if this._UIinventory15On[67][n + 44] == 1:
                removeImage(this._UIinventory15[67][n + 44])
            this._UIinventory15[67][n] = addImgInst("HoleWisdomCard.png")
            GrowImgInstREAL(this._UIinventory15[67][round(n)], 1, 1, 1, "OriginCentered")
            attachImageToActor(
                this._UIinventory15[67][n],
                save.OriginPixelActor[7], round(15
                  + 85 * (n - 11 * floor(n / 11))), round(57
                  + 98 * floor(n / 11)), 1
            )
            this._UIinventory15On[67][n] = 1
            this._UIinventory15[67][n].set_scaleX(0)
            this._UIinventory15[67][n + 44] = addImgInst(CustomLists.SlabItemSort[floor(this._GenINFO[197][n])]
              + ".png")
            GrowImgInstREAL(this._UIinventory15[67][round(n
              + 44)], 1, 1, 1, "OriginCentered")
            attachImageToActor(
                this._UIinventory15[67][n + 44],
                save.OriginPixelActor[7], round(18
                  + 85 * (n - 11 * floor(n / 11))), round(67
                  + 98 * floor(n / 11)), 1
            )
            this._UIinventory15On[67][n + 44] = 1
            this._UIinventory15[67][n + 44].set_scaleX(0)
            if this._GenINFO[198][n] == 0:
                this._DRI = n
                for index4 in range(round(1 + this._GenINFO[210])):
                    this._UIinventory15[67][round(this._DRI
                      + 44 * index4)].set_scaleX(1)
                    this._UIinventory15[67][round(this._DRI + 44 * index4)].set_alpha(0)
                    moveImageBy(this._UIinventory15[67][round(this._DRI
                      + 44 * index4)], 0, -10, 0, Easing.linear)
                    fadeImageTo(this._UIinventory15[67][round(this._DRI
                      + 44 * index4)], 1, 0.5, Easing.quadOut)
                    moveImageBy(this._UIinventory15[67][round(this._DRI
                      + 44 * index4)], 0, 10, 0.5, Easing.quadOut)
                if this._GenINFO[210] == 1:
                    this._GenINFO[202][n] = 1
                    AdjustImgInst("width", this._UIinventory15[67][n], 100)
                    AdjustImgInst("width", this._UIinventory15[67][n + 44], 0)
    if "f3" == this._TRIGGEREDtext:
        this._GenINFO[207][0] = -1
        this._GenINFO[207][1] = -1
        this._DN1 = -1
        this._GenINFO[207][2] = -1
        for n in range(3):
            while this._DN1 == this._GenINFO[207][0]
                or this._DN1 == this._GenINFO[207][1]
                or this._DN1 == this._GenINFO[207][2]:
                this._DN1 = randomInt(0, floor(min(9, max(2, 2 + (min(1, this._GenINFO[196] / 4) + (min(3, (this._GenINFO[196] + 2) / 4) + min(3, floor(pow(randomFloat(), 2) * (this._GenINFO[196] + 2) / 3))))))))
            this._GenINFO[207][n] = this._DN1
            this._GenINFO[207][n + 3] = floor(max(1, (1
              + this._GenINFO[196] / 3 + 1.5
              * randomFloat()) * this._GenINFO[201]))
            this._GenINFO[207][n + 3] = floor(this._GenINFO[207][n
              + 3] * Holes("AllMonuments_BonusLVs", 0, 0))
            if n == 0
                and randomFloat() < Holes("Wisdom_OpalRewardChanceDEC", 0, 0) * pow(0.5, this._GenINFO[208][10]):
                this._GenINFO[207][n] = 10
                this._GenINFO[207][n + 3] = 1
            if randomFloat() < Holes("Justice_BlueChestChanceDEC", 0, 0):
                this._GenINFO[207][n + 6] = 1
                this._GenINFO[207][n + 3] = round(2 * this._GenINFO[207][n + 3])
            else:
                this._GenINFO[207][n + 6] = 0
        if this._UIinventory15On[67][89] == 0:
            attachImageToActor(
                this._UIinventory15[67][89],
                save.OriginPixelActor[7], 233, 22, 1
            )
            this._UIinventory15On[67][89] = 1
        for n in range(3):
            attachImageToActor(
                this._UIinventory15[67][round(100 + n)],
                save.OriginPixelActor[7], round(327 + 103 * n), 154, 1
            )
            this._UIinventory15On[67][round(100 + n)] = 1
            if this._UIinventory15On[67][round(103 + n)] == 1:
                removeImage(this._UIinventory15[67][round(103 + n)])
                this._UIinventory15On[67][round(103 + n)] = 0
            this._UIinventory15[67][round(103 + n)] = addImgInst("HoleBraveryChest.png")
            if this._GenINFO[207][n + 6] == 1:
                this._UIinventory15[67][round(103
                  + n)] = addImgInst("HoleBraveryChestB.png")
            GrowImgInstREAL(this._UIinventory15[67][round(103
              + n)], 1, 1, 1, "OriginCentered")
        for n in range(3):
            if this._UIinventory15On[67][round(103 + n)] == 0:
                attachImageToActor(
                    this._UIinventory15[67][round(103 + n)],
                    save.OriginPixelActor[7], round(340 + 103 * n), 146, 1
                )
            this._UIinventory15[67][round(103 + n)].set_alpha(1)
            this._UIinventory15On[67][round(103 + n)] = 1
            AdjustImgInst("width", this._UIinventory15[67][round(103 + n)], 0)
            AdjustImgInst("height", this._UIinventory15[67][round(103 + n)], 0)
            GrowImgInstREAL(this._UIinventory15[67][round(103
              + n)], 95, 95, 1, "Bounce Out")
            this._UIinventory15[67][round(103 + n)].set_rotation(90)
            spinImageTo(this._UIinventory15[67][round(103 + n)], 360, 1, Easing.expoOut)
        if this._UIinventory15On[67][97] == 0:
            attachImageToActor(
                this._UIinventory15[67][97],
                save.OriginPixelActor[7], 410, 23, 1
            )
            GrowImgInstREAL(this._UIinventory15[67][97], 1, 1, 1, "OriginCentered")
            this._UIinventory15[67][97].set_alpha(1)
            this._UIinventory15On[67][97] = 1
            AdjustImgInst("width", this._UIinventory15[67][97], 0)
            AdjustImgInst("height", this._UIinventory15[67][97], 0)
            GrowImgInstREAL(this._UIinventory15[67][97], 100, 100, 2.5, "Bounce Out")
    if "f4" == this._TRIGGEREDtext:
        for n in range(len(this._UIinventory15[67])):
            if this._UIinventory15On[67][n] == 1:
                fadeImageTo(this._UIinventory15[67][n], 0, 0.8, Easing.linear)
        runLater(1000, this.actor) given t:
            for n in range(len(this._UIinventory15[67])):
                if this._UIinventory15On[67][n] == 1:
                    removeImage(this._UIinventory15[67][n])
            for n in range(10):
                if this._GenINFO[208][n] > 0:
                    save.Holes[15][round(n + 20)] += this._GenINFO[208][round(n)]
            t = 0
            i = floor(this._GenINFO[208][10])
            while t < i:
                n = [t++]
                runLater(1000 * (1 + 0.2 * n[0]), this.actor) with t = n given i:
                    save.Holes[7][12] = round(save.Holes[7][12] + 1)
                    this._DN1 = Holes("createOpal", round((480
                      - 51.5 * (this._GenINFO[208][10] - 1))
                      + 103 * t[0]), 152)
            runLater(500, this.actor) given t:
                this._GenINFO[75] = "Yes,_quite_the_game_that_was._I'll_need_to_ruminate_over_the_intricacies_of_what_transpired_as_to_maximize_my_potential_next_game..."
                t = 0
                while t < len(str(this._GenINFO[75])):
                    n = [t++]
                    runLater(30 * n[0], this.actor) with t = n:
                        if len(str(this._GenINFO[74])) == t[0]:
                            this._GenINFO[74] = str(this._GenINFO[74])
                              + str(this._GenINFO[75]).charAt(t[0])
            this._GenINFO[55] = 0
            this._GenINFO[193] = 0
if "d" in this._TRIGGEREDtext
    and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 15
    and save.CurrentMap == 216:
    if len(this._UIinventory15[83]) == 0:
        for index5 in range(16):
            this._UIinventory15[83].push([])
            this._UIinventory15On[83].push([])
            this._DRI = index5
            for index6 in range(60):
                this._UIinventory15[83][floor(this._DRI)].push("Nah")
                this._UIinventory15On[83][floor(this._DRI)].push(0)
    for n in range(16):
        this._DRI = n
        this._DN1 = Holes2("Fount_SpaceXY", this._DRI, 0)
        this._DN2 = Holes2("Fount_SpaceXY", this._DRI, 1)
        if Holes2("SpacesOwned", 0, 0) > this._DRI:
            if this._UIinventory15On[83][floor(this._DRI)][0] == 0:
                this._UIinventory15[83][floor(this._DRI)][0] = addImgInst("HoleFountainSpace.png")
                this._UIinventory15On[83][floor(this._DRI)][0] = 1
                attachImageToActor(
                    this._UIinventory15[83][floor(this._DRI)][0],
                    save.OriginPixelActor[6], round(this._DN1
                      + -28), round(this._DN2
                      + -19), 1
                )
            for index7 in range(len(save.Holes[29][floor(this._DRI)])):
                if this._UIinventory15On[83][floor(this._DRI)][round(index7 + 1)] == 0:
                    this._UIinventory15[83][floor(this._DRI)][round(index7
                      + 1)] = addImgInst("HoleFountainCoin"
                      + save.Holes[29][floor(this._DRI)][index7]
                      + ".png")
                    this._UIinventory15On[83][floor(this._DRI)][round(index7 + 1)] = 1
                    attachImageToActor(
                        this._UIinventory15[83][floor(this._DRI)][round(index7 + 1)],
                        save.OriginPixelActor[6], round(this._DN1
                          + -18 + index7 % 2 * -3), round(this._DN2
                          + -42 + -7 * index7), 1
                    )
                    this._UIinventory15[83][floor(this._DRI)][round(index7
                      + 1)].set_alpha(0)
                    fadeImageTo(this._UIinventory15[83][floor(this._DRI)][round(index7
                      + 1)], 1, 0.4, Easing.quadOut)
                    moveImageBy(this._UIinventory15[83][floor(this._DRI)][round(index7
                      + 1)], 0, 15, 0.75, Easing.quadOut)
            if save.Holes[34][floor(this._DRI)] >= 1
                and len(save.Holes[29][floor(this._DRI)]) >= 1:
                if this._UIinventory15On[83][floor(this._DRI)][55] == 0:
                    this._UIinventory15[83][floor(this._DRI)][55] = addImgInst("HoleFountainCrown"
                      + save.Holes[34][floor(this._DRI)]
                      + ".png")
                    this._UIinventory15On[83][floor(this._DRI)][55] = 1
                    attachImageToActor(
                        this._UIinventory15[83][floor(this._DRI)][55],
                        save.OriginPixelActor[6], round(this._DN1 + -18),
                        round(this._DN2 + -38 + -7
                          * (len(save.Holes[29][floor(this._DRI)]) - 1)), 1
                    )
                    this._UIinventory15[83][floor(this._DRI)][55].set_alpha(0)
                    fadeImageTo(this._UIinventory15[83][floor(this._DRI)][55], 1, 0.4, Easing.quadOut)
                moveImageTo(
                    this._UIinventory15[83][floor(this._DRI)][55], round(this._DN1
                      + -18),
                    round(this._DN2 + -38 + -7
                      * (len(save.Holes[29][floor(this._DRI)])
                      - 1)), 0.5, Easing.quadOut
                )
                bringImageToFront(this._UIinventory15[83][floor(this._DRI)][55])
if "e" in this._TRIGGEREDtext:
    this._DN3 = StringTools.replace(this._TRIGGEREDtext, "e", "")
    this._DRI = this._DN3
    if len(save.Holes[29][floor(this._DN3)]) >= 1:
        for n in range(len(save.Holes[29][floor(this._DRI)])):
            save.Holes[9][round(30 + save.Holes[29][floor(this._DRI)][n])] += Holes2("Fount_CurrencyTotValue", save.Holes[29][floor(this._DRI)][n], 0)
                * (
                    1
                    + len(save.Holes[29][floor(this._DRI)])
                    * Holes("B_UPG", 95, 10) / 100
                )
            if save.Holes[34][floor(this._DRI)] >= 1:
                save.Holes[9][round(30 + save.Holes[29][floor(this._DRI)][n])] += max(1, Holes2("Fount_RoyalMulti", 0, 0)
                  - 1)
                    * Holes2(
                        "Fount_CurrencyTotValue",
                        save.Holes[29][floor(this._DRI)][n], 0
                    )
                    * (
                        1
                        + len(save.Holes[29][floor(this._DRI)])
                        * Holes("B_UPG", 95, 10) / 100
                    )
            if randomFloat() < Holes2("Fount_LuckyCoinChance", save.Holes[29][floor(this._DRI)][n], 0):
                save.Holes[30][round(save.Holes[29][floor(this._DRI)][n])] = round(save.Holes[30][round(save.Holes[29][floor(this._DRI)][n])]
                  + 1)
        save.Holes[34][floor(this._DRI)] = 0
        this._DN3 = len(save.Holes[29][floor(this._DRI)])
        save.Holes[29][floor(this._DRI)] = []
        this._DN4 = len(this._UIinventory15[83][floor(this._DRI)])
        for n in range(ceil(min(1, max(1, this._DN3 - 1)) + ceil(max(1, this._DN3 - 1) / 2))):
            this._UIinventory15[84].push(addImgInst("CavePopup1.png"))
            this._UIinventory15On[84].push(1)
            attachImageToActor(
                this._UIinventory15[84][round(len(this._UIinventory15[84]) - 1)],
                save.OriginPixelActor[6],
                floor(Holes2("Fount_SpaceXY", this._DRI, 0) + (-1 + randomInt(-5, 5))),
                floor(Holes2("Fount_SpaceXY", this._DRI, 1)
                  + (-14 * n + (-10 + randomInt(-5, 5)))), 1
            )
            GrowImgInstREAL(this._UIinventory15[84][round(len(this._UIinventory15[84])
              - 1)], 1, 1, 1, "OriginCentered")
            spinImageTo(this._UIinventory15[84][round(len(this._UIinventory15[84])
              - 1)], randomInt(300, 540)
              * pow(-1, randomInt(1, 2)), 2, Easing.linear)
            moveImageBy(this._UIinventory15[84][round(len(this._UIinventory15[84])
              - 1)], randomInt(-20, 20), randomInt(-20, 20), 2, Easing.quadOut)
            fadeImageTo(this._UIinventory15[84][round(len(this._UIinventory15[84])
              - 1)], 0, randomFloatBetween(0.7, 1.2), Easing.quadIn)
            this._GenINFO[268] = 30
        for n in range(round(this._DN4 - 1)):
            if this._UIinventory15On[83][floor(this._DRI)][round(this._DN4 - (n + 1))] == 1:
                removeImage(this._UIinventory15[83][floor(this._DRI)][round(this._DN4
                  - (n + 1))])
                this._UIinventory15[83][floor(this._DRI)][round(this._DN4
                  - (n + 1))] = "nah"
                this._UIinventory15On[83][floor(this._DRI)][round(this._DN4
                  - (n + 1))] = 0
```

**Uses:** `AdjustImgInst`, `DropSomething`, `GrowImgInstREAL`, `Holes`, `Holes2`, `PlaySound`, `addImgInst`, `charAt`, `indexOf`, `push`, `set_alpha`, `set_rotation`, `set_scaleX`, `splice`, `split`  
**Reads:** `Cards`, `CurrentMap`, `CustomLists`, `GetPlayersUsernames`, `Holes`, `OptionsListAccount`, `OriginPixelActor`, `UserInfo`  

### _customEvent_HoleStuffz

**Tables:** `HolesBuildings[*][1]`, `HolesInfo[0][*]`, `HolesInfo[1][*]`, `HolesInfo[2][*]`, `HolesInfo[3][*]`, `HolesInfo[40][*]`, `HolesInfo[4][*]`

```python
HolesInfo_entry = CustomLists.HolesInfo[1][round(Holes("CavernsOwned", 0, 0))]
if "a" in this._TRIGGEREDtext and this._GenINFO[40] == 0:
    this._GenINFO[40] = 1
    AdjustImgInst("width", this._UIinventory15[28], 1100)
    AdjustImgInst("height", this._UIinventory15[28], 700)
    this._UIinventory15[28].set_alpha(0)
    attachImageToActor(this._UIinventory15[28], this.actor, -20, -20, 1)
    this._UIinventory15On[28] = 1
    fadeImageTo(this._UIinventory15[28], 1, 0.4, Easing.linear)
    runLater(670, this.actor):
        fadeImageTo(this._UIinventory15[28], 0, 1, Easing.linear)
    runLater(2000, this.actor):
        if this._UIinventory15On[28] == 1:
            removeImage(this._UIinventory15[28])
            this._UIinventory15On[28] = 0
            this._GenINFO[40] = 0
            this._GenINFO[98] = 0
if "z" in this._TRIGGEREDtext and this._GenINFO[40] == 0:
    this._GenINFO[40] = 1
    AdjustImgInst("width", this._UIinventory15[28], 1100)
    AdjustImgInst("height", this._UIinventory15[28], 700)
    this._UIinventory15[28].set_alpha(0)
    attachImageToActor(this._UIinventory15[28], this.actor, -20, -20, 1)
    this._UIinventory15On[28] = 1
    fadeImageTo(this._UIinventory15[28], 1, 0.1, Easing.linear)
    runLater(120, this.actor):
        fadeImageTo(this._UIinventory15[28], 0, 0.1, Easing.linear)
    runLater(2000, this.actor):
        if this._UIinventory15On[28] == 1:
            removeImage(this._UIinventory15[28])
            this._UIinventory15On[28] = 0
            this._GenINFO[40] = 0
if "b" in this._TRIGGEREDtext:
    this._GenINFO[74] = ""
    this._DN1 = 29
    if this._UIinventory15On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory15[floor(this._DN1)])
        this._UIinventory15On[floor(this._DN1)] = 0
    this._DN1 = 30
    if this._UIinventory15On[floor(this._DN1)] == 1:
        removeImage(this._UIinventory15[floor(this._DN1)])
        this._UIinventory15On[floor(this._DN1)] = 0
    for s in range(4):
        this._DN1 = ["64", "66", "83", "84"][s]
        for index in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][index] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][index])
                this._UIinventory15On[floor(this._DN1)][index] = 0
        this._UIinventory15[floor(this._DN1)] = []
        this._UIinventory15On[floor(this._DN1)] = []
    this._DN1 = max(
        0,
        save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]
    )
    this._TRIGGEREDtext = "h"
    this._customEvent_CavernStuffz2()
    save.ExpType = if this._DN1 == 1 then 1 else if this._DN1 == 7 then 6 else if this._DN1 == 11 then 3 else if this._DN1 == 16 then 4 else 0
    this._UIinventory15[29] = addImgInst("HoleBG" + floor(this._DN1 / 5) + ".png")
    attachImageToActor(
        this._UIinventory15[29],
        save.OriginPixelActor[6], 0, 456, 1
    )
    this._UIinventory15On[29] = 1
    this._UIinventory15[30] = if this._DN1 == 10
        then addImgInst(
            "HolePOI10_"
            + Holes("JarAesthetic", 0, 0) + ".png"
        )
        else addImgInst("HolePOI" + this._DN1 + ".png")
    AdjustImgInst("width", this._UIinventory15[30], 200)
    AdjustImgInst("height", this._UIinventory15[30], 200)
    attachImageToActor(
        this._UIinventory15[30],
        save.OriginPixelActor[6],
        round(120 + CustomLists.HolesInfo[0][round(2 * this._DN1)]),
        round(703 + CustomLists.HolesInfo[0][round(1 + 2 * this._DN1)]), 1
    )
    this._UIinventory15On[30] = 1
    if this._DN1 == 8:
        this._GenINFO[117] = -1
    if this._DN1 == 13:
        for index2 in range(5):
            this._UIinventory15[66].push(addImgInst("HoleGambit" + index2 + ".png"))
            this._UIinventory15On[66].push(1)
            this._DT1 = "74,216,450,570,680"
            this._DT2 = "-50,-76,-100,-40,-22"
            attachImageToActor(
                this._UIinventory15[66][index2],
                save.OriginPixelActor[6], round(100
                  + this._DT1.split(",")[index2]), round(800
                  + this._DT2.split(",")[index2]), 1
            )
            AdjustImgInst("width", this._UIinventory15[66][index2], 200)
            AdjustImgInst("height", this._UIinventory15[66][index2], 200)
            if Holes("GambitChallengeUnlocked", round(index2 + 1), 0) == 0:
                this._UIinventory15[66][index2].set_alpha(0)
    if this._DN1 == 10:
        this._TRIGGEREDtext = "i"
        this._customEvent_CavernStuffz2()
    if this._DN1 == 15:
        this._TRIGGEREDtext = "d"
        this._customEvent_CavernStuffz3()
    this._TRIGGEREDtext = if this._DN1 == 0 then "c" else if this._DN1 == 1 then "cd0" else if this._DN1 == 7 then "cd1" else if this._DN1 == 8 then "cd101" else if this._DN1 == 11 then "cd2" else if this._DN1 == 14 then "cd102" else if this._DN1 == 16 then "cd3" else if this._DN1 == 17 then "cd103" else "c"
if "c" in this._TRIGGEREDtext:
    for s in range(len(save.MapMonstersList)):
        this._DN1 = s
        if save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE == 1:
            save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE = 3
            s = save.MapMonstersList[floor(this._DN1)]
            temp = save.NodeY[floor(save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE)]
            temp -= save.MonsterDefinitionsGET[save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterType].HeightOfMonster
            s.setY(
                temp
                + (
                    save.MonsterDefinitionsGET[save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterType].HeightOfMonster
                      - 50
                ) / 2
            )
            if save.MapMonstersList[floor(this._DN1)].ActorEvents_1._TempMonster == 1:
                save.MonsterHP[floor(save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterID)] = -69.42069
    runLater(10, this.actor) given e:
        e = 0
        i = save.MapMonstersList[1].ActorEvents_1._ImgInstList
        while e < len(i):
            s = i[e]
            e += 1
            setYForImage(s, 1354)
            s.set_scaleX(0)
            fadeImageTo(s, 0, 0, Easing.linear)
            s.set_alpha(0)
if "d" in this._TRIGGEREDtext:
    if "cd101" == this._TRIGGEREDtext:
        for s in range(8):
            this._DN1 = round(4 + s)
            if save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE == 3:
                save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE = 1
                s = save.MapMonstersList[floor(this._DN1)]
                s.setY(
                    save.NodeY[floor(save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE)]
                    - save.MonsterDefinitionsGET[save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterType].HeightOfMonster
                )
    elif "cd102" == this._TRIGGEREDtext:
        for s in range(8):
            this._DN1 = round(12 + s)
            if save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE == 3:
                save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE = 1
                s = save.MapMonstersList[floor(this._DN1)]
                s.setY(
                    save.NodeY[floor(save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE)]
                    - save.MonsterDefinitionsGET[save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterType].HeightOfMonster
                )
    elif "cd103" == this._TRIGGEREDtext:
        i = cache.DNSM.TotStatMAP
        if cache.DNSM.TotStatMAP.Drop_Rarity is set:
            deletei.Drop_Rarity
        for s in range(8):
            this._DN1 = round(20 + s)
            if save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE == 3:
                save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE = 1
                s = save.MapMonstersList[floor(this._DN1)]
                s.setY(
                    save.NodeY[floor(save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE)]
                    - save.MonsterDefinitionsGET[save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterType].HeightOfMonster
                )
    else:
        this._TRIGGEREDtext = StringTools.replace(this._TRIGGEREDtext, "b", "")
        this._TRIGGEREDtext = StringTools.replace(this._TRIGGEREDtext, "c", "")
        this._DN1 = StringTools.replace(this._TRIGGEREDtext, "d", "")
        if save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE == 3:
            save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE = 1
            if this._DN1 == 2:
                s = save.MapMonstersList[floor(this._DN1)]
                temp = save.NodeY[floor(save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE)]
                temp -= save.MonsterDefinitionsGET[save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterType].HeightOfMonster
                s.setY(
                    -60 + temp
                    + (
                        save.MonsterDefinitionsGET[save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterType].HeightOfMonster
                          - 50
                    ) / 2
                )
            else:
                s = save.MapMonstersList[floor(this._DN1)]
                temp = save.NodeY[floor(save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterNODE)]
                temp -= save.MonsterDefinitionsGET[save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterType].HeightOfMonster
                s.setY(
                    temp
                    + (
                        save.MonsterDefinitionsGET[save.MapMonstersList[floor(this._DN1)].ActorEvents_1._MonsterType].HeightOfMonster
                          - 50
                    ) / 2
                )
            if this._DN1 == 1:
                runLater(10, this.actor) given t:
                    t = 0
                    i = save.MapMonstersList[floor(this._DN1)].ActorEvents_1._ImgInstList
                    while t < len(i):
                        s = i[t]
                        t += 1
                        setYForImage(s, 840 + randomInt(-35, 35))
                        s.set_alpha(1)
                        s.set_scaleX(1)
if "e" in this._TRIGGEREDtext:
    if this._UIinventory15On[31] == 1:
        if save.Holes[11][18] == 2:
            save.Holes[11][18] = 2.05
        if save.Holes[3][0] > 0 and save.Holes[11][18] == 2.2:
            save.Holes[11][18] = 2.3
    this._GenINFO[44] = 0
    this._GenINFO[70] = 0
    this._GenINFO[49] = 0
    for index3 in range(12):
        this._DN1 = 31 + index3
        if index3 == 11:
            this._DN1 = 49
        if this._DN1 in (32, 36, 37, 38, 39):
            for index4 in range(len(this._UIinventory15On[floor(this._DN1)])):
                if this._UIinventory15On[floor(this._DN1)][index4] == 1:
                    removeImage(this._UIinventory15[floor(this._DN1)][index4])
                    this._UIinventory15On[floor(this._DN1)][index4] = 0
        elif this._UIinventory15On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory15[floor(this._DN1)])
            this._UIinventory15On[floor(this._DN1)] = 0
    this._DN1 = 47
    for temp in range(len(this._UIinventory15On[floor(this._DN1)])):
        if this._UIinventory15On[floor(this._DN1)][temp] == 1:
            removeImage(this._UIinventory15[floor(this._DN1)][temp])
            this._UIinventory15On[floor(this._DN1)][temp] = 0
    this._DN1 = 48
    for temp in range(len(this._UIinventory15On[floor(this._DN1)])):
        if this._UIinventory15On[floor(this._DN1)][temp] == 1:
            removeImage(this._UIinventory15[floor(this._DN1)][temp])
            this._UIinventory15On[floor(this._DN1)][temp] = 0
    this._UIinventory15[48] = []
    this._UIinventory15On[48] = []
if "f" in this._TRIGGEREDtext:
    save.MenuType2 = 68
    if len(this._UIinventory15[48]) < 1:
        this._UIinventory15[48].push(addImgInst("HoleUIbgC.png"))
        this._UIinventory15On[48].push(1)
        this._UIinventory15[48].push(addImgInst("HoleUIbgOpal.png"))
        this._UIinventory15On[48].push(1)
        this._UIinventory15[48].push(addImgInst("HoleUIbgInv.png"))
        this._UIinventory15On[48].push(1)
        this._UIinventory15[48].push(addImgInst("OpalGive.png"))
        this._UIinventory15On[48].push(1)
        for index5 in range(floor(min(100, Holes("OpalsOwnedToInvest", 0, 0)))):
            this._UIinventory15[48].push(addImgInst("Opal.png"))
            this._UIinventory15On[48].push(0)
    attachImageToActor(this._UIinventory15[40], this.actor, 855, 60, 1)
    this._UIinventory15On[40] = 1
    this._UIinventory15[41] = addImgInst("HoleUIbgInfo.png")
    attachImageToActor(this._UIinventory15[41], this.actor, 745, 60, 1)
    this._UIinventory15On[41] = 1
    attachImageToActor(this._UIinventory15[48][0], this.actor, 217, 34, 1)
    attachImageToActor(this._UIinventory15[48][1], this.actor, 217, 45, 1)
    attachImageToActor(this._UIinventory15[48][3], this.actor, 701, 51, 1)
    this._DN1 = max(0, len(this._UIinventory15[48]) - 4)
    for s in range(floor(this._DN1)):
        this._DN2 = 32 - 16 * min(1, floor(this._DN1 / 8))
          - 9.3 * min(1, floor(this._DN1 / 20))
          - 3.1 * min(1, floor(this._DN1 / 50))
        attachImageToActor(this._UIinventory15[48][s
          + 4], this.actor, round(310 + round(this._DN2 * s)), 51, 1)
        GrowImgInstREAL(this._UIinventory15[48][s + 4], 1, 1, 1, "OriginCentered")
        this._UIinventory15On[48][s + 4] = 1
    this._UIinventory15[31] = addImgInst("HoleUIbg.png")
    attachImageToActor(this._UIinventory15[31], this.actor, 60, 4, 1)
    this._UIinventory15On[31] = 1
    i = 0
    while i < 8:
        s = [i++]
        if s[0] < Holes("VillagersOwned", 0, 0):
            this._UIinventory15[32][s[0]] = addImgInst("HoleUItab" + s[0] + ".png")
        else:
            this._UIinventory15[32][s[0]] = addImgInst("HoleUItab8.png")
        attachImageToActor(this._UIinventory15[32][s[0]], this.actor, 82, round(73
          + 46 * s[0]), 1)
        this._UIinventory15On[32][s[0]] = 1
        attachImageToActor(this._UIinventory15[47][s[0]], this.actor, 172, round(108
          + 46 * s[0]), 1)
        this._UIinventory15On[47][s[0]] = 1
        AdjustImgInst("width", this._UIinventory15[47][s[0]], -8500)
        runLater(70 * s[0], this.actor) with t = s:
            GrowImgInstREAL(
                this._UIinventory15[47][t[0]], -100
                * round(
                    85
                    * max(
                        0,
                        min(
                            1,
                            (
                                Holes("VillagerExpREQ", t[0], 0)
                                - save.Holes[2][t[0]]
                            )
                            / Holes("VillagerExpREQ", t[0], 0)
                        )
                    )
                ), 100, 0.4, "Normal Out"
            )
    this._UIinventory15[33] = addImgInst("HoleUIbar.png")
    attachImageToActor(this._UIinventory15[33], this.actor, 190, 52, 1)
    this._UIinventory15On[33] = 1
    attachImageToActor(this._UIinventory15[48][2], this.actor, 568, 47, 1)
    this._UIinventory15[35] = addImgInst("HoleUIbarF.png")
    attachImageToActor(this._UIinventory15[35], this.actor, 806, 79, 1)
    this._UIinventory15On[35] = 1
    AdjustImgInst("width", this._UIinventory15[35], -56300)
    this._UIinventory15[49] = addImgInst("HoleUIbarG.png")
    attachImageToActor(
        this._UIinventory15[49], this.actor,
        round(792 + 100 * this._UIinventory15[35].get_scaleX() / 100), 79, 1
    )
    this._UIinventory15On[49] = 1
if "g" in this._TRIGGEREDtext:
    GrowImgInstREAL(
        this._UIinventory15[35], -100
        * round(
            563
            * max(
                0,
                min(
                    1,
                    (
                        Holes("VillagerExpREQ", this._GenINFO[42], 0)
                        - save.Holes[2][floor(this._GenINFO[42])]
                    )
                    / Holes("VillagerExpREQ", this._GenINFO[42], 0)
                )
            )
        ), 100, 0.5, "Normal Out"
    )
    this._GenINFO[68] = 30
    this._GenINFO[43] = "-1,-1"
    if this._UIinventory15On[34] == 1:
        removeImage(this._UIinventory15[34])
    for s in range(4):
        this._DN1 = 36 + s
        for index6 in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][index6] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][index6])
                this._UIinventory15On[floor(this._DN1)][index6] = 0
        this._UIinventory15[floor(this._DN1)] = []
        this._UIinventory15On[floor(this._DN1)] = []
    this._UIinventory15[34] = addImgInst("HoleUIvillager"
      + round(this._GenINFO[42]) + ".png")
    attachImageToActor(this._UIinventory15[34], this.actor, 191, 45, 1)
    this._UIinventory15On[34] = 1
    if this._GenINFO[42] == 0:
        this._UIinventory15[36].push(addImgInst("HoleUIexplorerBar0.png"))
        this._UIinventory15On[36].push(0)
        this._UIinventory15[36].push(addImgInst("HoleUIexplorerBar1.png"))
        this._UIinventory15On[36].push(0)
        this._UIinventory15[36].push(addImgInst("HoleUIexplorerBar2.png"))
        this._UIinventory15On[36].push(0)
        this._UIinventory15[36].push(addImgInst("HoleUIexplorerBar3.png"))
        this._UIinventory15On[36].push(0)
        this._UIinventory15[36].push(addImgInst("HoleUIexplorerBar4.png"))
        this._UIinventory15On[36].push(0)
        this._UIinventory15[36].push(addImgInst("HoleUIexplorerBar5.png"))
        this._UIinventory15On[36].push(0)
        this._UIinventory15[36].push(addImgInst("HoleUIexplorerFill"
          + floor(Holes("CavernsOwned", 0, 0) / 5)
          + ".png"))
        this._UIinventory15On[36].push(0)
        this._UIinventory15[36].push(addImgInst("HoleUIexplorerDiv.png"))
        this._UIinventory15On[36].push(0)
        this._UIinventory15[36].push(addImgInst("HoleUIexplorerSelf.png"))
        this._UIinventory15On[36].push(0)
        for index7 in range(floor(Holes("CavernsOwned", 0, 0) / 5 + 1)):
            attachImageToActor(this._UIinventory15[36][index7], this.actor, 208, round(158
              + 47 * index7), 1)
            this._UIinventory15On[36][index7] = 1
        if Holes("CavernsOwned", 0, 0) < 30:
            attachImageToActor(
                this._UIinventory15[36][6], this.actor, 825,
                round(161 + 47 * floor(Holes("CavernsOwned", 0, 0) / 5)), 1
            )
            this._UIinventory15On[36][6] = 1
            attachImageToActor(
                this._UIinventory15[36][7], this.actor, 825,
                round(161 + 47 * floor(Holes("CavernsOwned", 0, 0) / 5)), 1
            )
            this._UIinventory15On[36][7] = 1
            GrowImgInstREAL(this._UIinventory15[36][8], 1, 1, 1, "OriginCentered")
            attachImageToActor(
                this._UIinventory15[36][8], this.actor, 825,
                round(167 + 47 * floor(Holes("CavernsOwned", 0, 0) / 5)), 1
            )
            this._UIinventory15On[36][8] = 1
        this._DN1 = round(
            Holes("CavernsOwned", 0, 0) - 5
            * floor(Holes("CavernsOwned", 0, 0) / 5) - 5
        )
        AdjustImgInst("width", this._UIinventory15[36][6], 8100
          * this._DN1 + 100 * HolesInfo_entry)
        setXForImage(this._UIinventory15[36][7], round(HolesInfo_entry
          + 823 - -81 * this._DN1))
        setXForImage(this._UIinventory15[36][8], round(HolesInfo_entry
          + 811 - -81 * this._DN1))
    if this._GenINFO[42] == 1:
        this._GenINFO[50] = round(ceil(Holes("SchematicsAvailable", 0, 0) / 6) + -1)
        this._UIinventory15[36].push(addImgInst("HoleUIbuildBG.png"))
        attachImageToActor(this._UIinventory15[36][0], this.actor, 206, 154, 1)
        this._UIinventory15On[36].push(1)
        this._UIinventory15[36].push(addImgInst("HoleUIbuildSel.png"))
        attachImageToActor(this._UIinventory15[36][1], this.actor, 206, 154, 1)
        this._UIinventory15On[36].push(1)
        this._UIinventory15[36][1].set_alpha(0)
        if this._GenINFO[48] != -1:
            this._DRI = round(this._GenINFO[48] - 6 * floor(this._GenINFO[46]))
            if this._DRI >= 0 and this._DRI < 12:
                this._UIinventory15[36][1].set_alpha(1)
                setXForImage(this._UIinventory15[36][1], round(208
                  + 99 * (this._DRI - 6 * floor(this._DRI / 6))))
                setYForImage(this._UIinventory15[36][1], round(150
                  + 95 * floor(this._DRI / 6)))
        for index8 in range(12):
            this._DN1 = round(6 * floor(this._GenINFO[46]) + index8)
            if this._DN1 >= Holes("SchematicsAvailable", 0, 0):
                this._UIinventory15[37].push(addImgInst("Blank.png"))
                this._UIinventory15[38].push(addImgInst("Blank.png"))
            else:
                this._UIinventory15[37].push(addImgInst("HoleUIbuildSq"
                  + min(4, CustomLists.HolesBuildings[floor(CustomLists.HolesInfo[40 = BuildCost][floor(this._DN1)])][1])
                  + ".png"))
                this._UIinventory15[38].push(addImgInst("HoleUIbuildUpg"
                  + CustomLists.HolesInfo[40 = BuildCost][floor(this._DN1)]
                  + ".png"))
            attachImageToActor(this._UIinventory15[37][index8], this.actor, round(214
              + 99 * (index8 - 6 * floor(index8 / 6))), round(159
              + 95 * floor(index8 / 6)), 1)
            this._UIinventory15On[37].push(1)
            attachImageToActor(this._UIinventory15[38][index8], this.actor, round(214
              + 99 * (index8 - 6 * floor(index8 / 6))), round(159
              + 95 * floor(index8 / 6)), 1)
            this._UIinventory15On[38].push(1)
    if this._GenINFO[42] == 2:
        this._UIinventory15[36].push(addImgInst("HoleUIcosmobg.png"))
        attachImageToActor(this._UIinventory15[36][0], this.actor, 210, 158, 1)
        this._UIinventory15On[36].push(1)
        for s in range(9):
            if save.Holes[4][s] > 0:
                this._UIinventory15[37].push(addImgInst("HoleUIcosmoUpgA1.png"))
            elif save.Holes[4][floor(max(0, s - 1))] > 0 or s == 0:
                this._UIinventory15[37].push(addImgInst("HoleUIcosmoUpgA0.png"))
            else:
                this._UIinventory15[37].push(addImgInst("Blank.png"))
            attachImageToActor(
                this._UIinventory15[37][s], this.actor,
                round(CustomLists.HolesInfo[2][round(2 * s)]),
                round(CustomLists.HolesInfo[2][round(1 + 2 * s)]), 1
            )
            this._UIinventory15On[37].push(1)
        for s in range(12):
            if save.Holes[5][s] > 0:
                this._UIinventory15[38].push(addImgInst("HoleUIcosmoUpgB1.png"))
            elif save.Holes[5][floor(max(0, s - 1))] > 0 or s == 0:
                this._UIinventory15[38].push(addImgInst("HoleUIcosmoUpgB0.png"))
            else:
                this._UIinventory15[38].push(addImgInst("Blank.png"))
            attachImageToActor(
                this._UIinventory15[38][s], this.actor,
                round(CustomLists.HolesInfo[3][round(2 * s)]),
                round(CustomLists.HolesInfo[3][round(1 + 2 * s)]), 1
            )
            this._UIinventory15On[38].push(1)
        for s in range(12):
            if save.Holes[6][s] > 0:
                this._UIinventory15[39].push(addImgInst("HoleUIcosmoUpgC1.png"))
            elif save.Holes[6][floor(max(0, s - 1))] > 0 or s == 0:
                this._UIinventory15[39].push(addImgInst("HoleUIcosmoUpgC0.png"))
            else:
                this._UIinventory15[39].push(addImgInst("Blank.png"))
            attachImageToActor(
                this._UIinventory15[39][s], this.actor,
                round(CustomLists.HolesInfo[4][round(2 * s)]),
                round(CustomLists.HolesInfo[4][round(1 + 2 * s)]), 1
            )
            this._UIinventory15On[39].push(1)
        this._UIinventory15[36].push(addImgInst("HoleUIcosmoSel.png"))
        attachImageToActor(this._UIinventory15[36][1], this.actor, 0, 0, 1)
        this._UIinventory15On[36].push(1)
        this._UIinventory15[36][1].set_alpha(0)
    if this._GenINFO[42] == 3:
        this._GenINFO[123] = round(max(0, Holes("MeasurementsOwned", 0, 0) - 3))
        for index9 in range(5):
            this._UIinventory15[36].push(addImgInst("HoleUImeasureBG.png"))
            attachImageToActor(this._UIinventory15[36][index9], this.actor, 210, round(157
              + 55 * index9), 1)
            this._UIinventory15On[36].push(1)
            this._UIinventory15[36][index9].set_alpha(0)
            if round(index9 + this._GenINFO[120]) < Holes("MeasurementsOwned", 0, 0):
                this._UIinventory15[36][index9].set_alpha(1)
        this._UIinventory15[37].push(addImgInst("HoleUImeasureBar.png"))
        attachImageToActor(this._UIinventory15[37][0], this.actor, 812, 162, 1)
        this._UIinventory15On[37].push(1)
    if this._GenINFO[42] == 4:
        for index10 in range(5):
            if round(index10 + 5 * this._GenINFO[183]) < Holes("CavernsOwned", 0, 0):
                this._UIinventory15[36].push(addImgInst("HoleUIstudypage"
                  + this._GenINFO[183] + ".png"))
                attachImageToActor(this._UIinventory15[36][index10], this.actor, round(210
                  + 125 * index10), 139, 1)
                this._UIinventory15On[36].push(1)
                this._UIinventory15[36][index10].set_alpha(1)
                fadeImageTo(this._UIinventory15[36][index10], 1, 0.3
                  + 0.1 * index10, Easing.linear)
                moveImageBy(this._UIinventory15[36][index10], 0, 20
                  + randomInt(-3, 2), 0.5 + 0.1
                  * index10, Easing.quadOut)
                this._DT2 = "18,11,5,6,14,17"
                this._UIinventory15[37].push(addImgInst("PetTerritoryBar"
                  + this._DT2.split(",")[floor(min(5, save.Holes[26][round(index10 + 5 * this._GenINFO[183])]))]
                  + ".png"))
                attachImageToActor(this._UIinventory15[37][index10], this.actor, round(210
                  + 125 * index10), 158, 1)
                this._UIinventory15[37][index10].set_alpha(1)
                this._UIinventory15On[37].push(1)
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `Holes`, `_customEvent_CavernStuffz2`, `_customEvent_CavernStuffz3`, `addImgInst`, `get_scaleX`, `indexOf`, `push`, `setY`, `set_alpha`, `set_scaleX`, `split`  
**Reads:** `CustomLists`, `DNSM`, `ExpType`, `GetPlayersUsernames`, `Holes`, `MapMonstersList`, `MenuType2`, `MonsterDefinitionsGET`, `MonsterHP`, `NodeY`, `OriginPixelActor`, `UserInfo`  

### _customEvent_OwlStuffz

**Tables:** `Owlz[22][6]`, `Owlz[27][6]`

```python
if "Z" == this._TRIGGEREDtext:
    if save.MenuType2 == 71:
        this._GenINFO[149] = max(0, min(371, this._GenINFO[149]
          + 2 * (this._GenINFO[51] - save.NONdummies[0])
          * (371 / (1 + this._GenINFO[153]))))
        this._GenINFO[150] = floor(min(this._GenINFO[153], this._GenINFO[149]
          / (371 / (1 + this._GenINFO[153]))))
    if save.MenuType2 == 72:
        this._GenINFO[159] = max(0, min(371, this._GenINFO[159]
          + 2 * (this._GenINFO[51] - save.NONdummies[0])
          * (371 / (1 + this._GenINFO[163]))))
        this._GenINFO[160] = floor(min(this._GenINFO[163], this._GenINFO[159]
          / (371 / (1 + this._GenINFO[163]))))
    if save.MenuType2 == 68:
        if IsXYmouseWithinBounds(70, 188, 44, 446) == 1:
            this._DN1 = round(this._GenINFO[42]
              + (this._GenINFO[51] - save.NONdummies[0]))
            if this._DN1 < Holes("VillagersOwned", 0, 0)
                and this._DN1 >= 0
                and this._DN1 != this._GenINFO[42]:
                this._GenINFO[42] = this._DN1
                this._TRIGGEREDtext = "g"
                this._customEvent_HoleStuffz()
        elif this._GenINFO[42] == 1 and IsXYmouseWithinBounds(210, 834, 157, 438) == 1:
            this._GenINFO[45] = max(0, min(164, this._GenINFO[45]
              + (this._GenINFO[51] - save.NONdummies[0])
              * (164 / (1 + this._GenINFO[50]))))
            this._GenINFO[46] = min(this._GenINFO[50], this._GenINFO[45]
              / (164 / (1 + this._GenINFO[50])))
            if floor(this._GenINFO[46]) != floor(this._GenINFO[47]):
                this._GenINFO[47] = floor(this._GenINFO[46])
                this._TRIGGEREDtext = "g"
                this._customEvent_HoleStuffz()
        elif this._GenINFO[42] == 3 and IsXYmouseWithinBounds(210, 834, 157, 438) == 1:
            this._GenINFO[119] = max(0, min(252, this._GenINFO[119]
              + (this._GenINFO[51] - save.NONdummies[0])
              * (252 / (1 + this._GenINFO[123]))))
            this._GenINFO[120] = min(this._GenINFO[123], this._GenINFO[119]
              / (252 / (1 + this._GenINFO[123])))
            if floor(this._GenINFO[120]) != floor(this._GenINFO[121]):
                this._GenINFO[121] = floor(this._GenINFO[120])
                for index in range(5):
                    this._UIinventory15[36][index].set_alpha(0)
                    if round(index + this._GenINFO[120]) < Holes("MeasurementsOwned", 0, 0):
                        this._UIinventory15[36][index].set_alpha(1)
        elif this._GenINFO[42] == 4 and IsXYmouseWithinBounds(210, 834, 157, 438) == 1:
            this._DN1 = round(this._GenINFO[183])
            this._GenINFO[183] = round(max(0, min(ceil((Holes("CavernsOwned", 0, 0) - 5) / 5), this._GenINFO[183]
              + (this._GenINFO[51] - save.NONdummies[0]))))
            if this._DN1 != round(this._GenINFO[183]):
                this._TRIGGEREDtext = "g"
                this._customEvent_HoleStuffz()
    if save.MenuType2 == 69:
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 0:
            if IsXYmouseWithinBounds(374, 585, 194, 274) == 1:
                if this._GenINFO[53] != -1:
                    if not (this._GenINFO[51] - save.NONdummies[0] != -1
                        or save.Holes[9][floor(save.Holes[10][floor(this._GenINFO[53])])] < 0
                        or save.Holes[10][floor(this._GenINFO[53])] == 9):
                        save.Holes[10][floor(this._GenINFO[53])] = round(save.Holes[10][floor(this._GenINFO[53])]
                          + 1)
                    if this._GenINFO[51] - save.NONdummies[0] == 1
                        and save.Holes[10][floor(this._GenINFO[53])] != 0:
                        save.Holes[10][floor(this._GenINFO[53])] = round(save.Holes[10][floor(this._GenINFO[53])]
                          - 1)
                    this._TRIGGEREDtext = "c"
                    this._customEvent_CavernStuffz()
            elif not (IsXYmouseWithinBounds(24, 360, 170, 290) != 1
                and IsXYmouseWithinBounds(600, 934, 170, 290) != 1):
                if getMouseX() < 500:
                    this._DN1 = round(2 * (4 - floor((getMouseX() - 14) / 70)))
                else:
                    this._DN1 = round(2 * floor((getMouseX() - 594) / 70) + 1)
                if this._DN1 < Holes("BucketsOwned", 0, 0):
                    if this._GenINFO[53] != this._DN1:
                        this._GenINFO[53] = this._DN1
                        this._GenINFO[54][floor(this._GenINFO[53])] = 720
                    if not (this._GenINFO[51] - save.NONdummies[0] != -1
                        or save.Holes[9][floor(save.Holes[10][floor(this._DN1)])] < 0
                        or save.Holes[10][floor(this._DN1)] == 9):
                        save.Holes[10][floor(this._DN1)] = round(save.Holes[10][floor(this._DN1)]
                          + 1)
                    if this._GenINFO[51] - save.NONdummies[0] == 1
                        and save.Holes[10][floor(this._DN1)] != 0:
                        save.Holes[10][floor(this._DN1)] = round(save.Holes[10][floor(this._DN1)]
                          - 1)
                    this._TRIGGEREDtext = "c"
                    this._customEvent_CavernStuffz()
                    if this._GenINFO[53] != this._GenINFO[67]:
                        this._GenINFO[67] = this._GenINFO[53]
                        if this._GenINFO[53] != -1:
                            this._UIinventory15[45][11].set_alpha(0)
                            fadeImageTo(this._UIinventory15[45][11], 1, 0.33, Easing.expoOut)
                            setXForImage(this._UIinventory15[45][11], round(432
                              + 150 * pow(-1, (this._GenINFO[53] + 1) % 2)
                              + 70 * floor(this._GenINFO[53] / 2)
                              * pow(-1, (this._GenINFO[53] + 1) % 2)))
                        else:
                            fadeImageTo(this._UIinventory15[45][11], 0, 0.25, Easing.linear)
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 2:
            for index2 in range(floor(Holes("AmpStonesOwned", 0, 0))):
                if this._UIinventory15On[43][index2] == 1
                    and IsXYmouseWithinBounds(round(414 + 40 * index2), round(460 + 40 * index2), round(56 + -11.5 * pow(-1, index2)), round(102 + -11.5 * pow(-1, index2))) == 1:
                    if this._GenINFO[58] != index2:
                        this._GenINFO[58] = index2
                        setXForImage(this._UIinventory15[42][1], round(403
                          + 40 * index2))
                        setYForImage(this._UIinventory15[42][1], round(52
                          + -11.5 * pow(-1, index2)))
                    if this._GenINFO[51] - save.NONdummies[0] == 1:
                        if save.Holes[12][index2] > 0:
                            this._UIinventory15[43][index2].set_rotation(45)
                            spinImageTo(this._UIinventory15[43][index2], 0, 1, Easing.elasticOut)
                            save.Holes[12][index2] = max(0, save.Holes[12][index2] - 1)
                    elif save.Holes[12][index2] < Holes("AmpStoneMAX", index2, 0):
                        AdjustImgInst("width", this._UIinventory15[43][index2], 70)
                        AdjustImgInst("height", this._UIinventory15[43][index2], 70)
                        GrowImgInstREAL(this._UIinventory15[43][index2], 100, 100, 1, "Bounce Out")
                        save.Holes[12][index2] += 1
    this._GenINFO[51] = save.NONdummies[0]
else:
    if "a" in this._TRIGGEREDtext:
        this._DN1 = StringTools.replace(this._TRIGGEREDtext, "a", "")
        if save.OptionsListAccount[253] >= Summoning("OwlCost", this._DN1, 0):
            if this._GenINFO[240] == 1:
                PlaySound("aBlingS")
            this._GenINFO[240] = 0
            save.OptionsListAccount[253] -= Summoning("OwlCost", this._DN1, 0)
            save.OptionsListAccount[floor(254
              + this._DN1)] = round(save.OptionsListAccount[floor(254 + this._DN1)]
              + 1)
            if this._DN1 == 1:
                this._DN1 = Summoning("OwlBonuses", -1, 0)
            if not (this._DN1 != 4 and this._DN1 != 8):
                save.OptionsListAccount[253] = 5
                save.OptionsListAccount[254] = 0
                save.OptionsListAccount[256] = 0
                save.OptionsListAccount[257] = 0
                save.OptionsListAccount[259] = 0
                save.OptionsListAccount[260] = 0
                save.OptionsListAccount[261] = 0
                save.OptionsListAccount[263] = 0
                if this._DN1 == 8:
                    save.OptionsListAccount[258] = 0
                    save.OptionsListAccount[264 = Orion shiny feathers owned] = 0
                this._GenINFO[0] = 1
                this._GenINFO[1] = 1
                this._DN1 = Summoning("OwlBonuses", -1, 0)
            this.abortTweenNumber("_FeatherDisp")
            this._FeatherDisp = save.OptionsListAccount[253]
            r = this.attributeTweens._FeatherDisp
            if null == r:
                (r = new TweenFloat()).doOnUpdate():
                    this._FeatherDisp = r.value
                this.attributeTweens._FeatherDisp = r
            r.tween(
                this._FeatherDisp,
                save.OptionsListAccount[253]
                + Summoning("OwlFeatherRate", 0, 0), Easing.linear, floor(1000
                  * (this._GenINFO[11] + 1))
            )
    if "b" in this._TRIGGEREDtext
        and (this._DN1 = StringTools.replace(this._TRIGGEREDtext, "b", ""), save.OptionsListAccount[267] >= Summoning("RooCost", this._DN1, 0) and (this._DN1 != 6 and this._DN1 != 11 or this._GenINFO[22] == 0)):
        save.OptionsListAccount[267] -= Summoning("RooCost", this._DN1, 0)
        save.OptionsListAccount[floor(268
          + this._DN1)] = round(save.OptionsListAccount[floor(268 + this._DN1)]
          + 1)
        if this._DN1 == 7
            or round(save.OptionsListAccount[floor(268 + this._DN1)]) == 1
            and this._DN1 == 2:
            this._GenINFO[13] = 1
        if this._DN1 == 3:
            this._DN1 = Summoning("RooBonuses", -1, 0)
        if not (this._DN1 != 6 and this._DN1 != 11):
            save.OptionsListAccount[290] = round(save.OptionsListAccount[290]
              + (10 + 5 * Summoning("RooMegafeather", 2, 0)
              + save.OptionsListAccount[302]
              + save.OptionsListAccount[277]))
            save.OptionsListAccount[267] = 5
            save.OptionsListAccount[268] = 0
            save.OptionsListAccount[269] = 0
            save.OptionsListAccount[270] = 0
            save.OptionsListAccount[272] = 0
            save.OptionsListAccount[273] = 0
            save.OptionsListAccount[275] = 0
            save.OptionsListAccount[276] = 0
            save.OptionsListAccount[277] = 0
            save.OptionsListAccount[278] = 0
            save.OptionsListAccount[280] = 0
            save.OptionsListAccount[288] = 0
            save.OptionsListAccount[289] = 0
            save.OptionsListAccount[281] = 0
            save.OptionsListAccount[282] = 0
            save.OptionsListAccount[283] = 0
            save.OptionsListAccount[284] = 0
            save.OptionsListAccount[285] = 0
            save.OptionsListAccount[286] = 0
            save.OptionsListAccount[297] = 0
            save.OptionsListAccount[298] = 0
            save.OptionsListAccount[299] = 0
            save.OptionsListAccount[300] = 0
            save.OptionsListAccount[301] = 0
            save.OptionsListAccount[302] = 0
            save.OptionsListAccount[303] = 0
            save.OptionsListAccount[304] = 0
            save.OptionsListAccount[287] = 0
            save.OptionsListAccount[288] = 0
            save.OptionsListAccount[289] = 0
            save.OptionsListAccount[296] = 0
            save.OptionsListAccount[297] = 0
            save.OptionsListAccount[298] = 0
            save.OptionsListAccount[299] = 0
            save.OptionsListAccount[300] = 0
            save.OptionsListAccount[301] = 0
            save.OptionsListAccount[302] = 0
            save.OptionsListAccount[303] = 0
            save.OptionsListAccount[304] = 0
            save.OptionsListAccount[305] = 0
            this._DN3 = Summoning("RooShinyMulti", -99, 0)
            this._DN1 = Summoning("RooBonuses", -1, 0)
            if this._DN1 == 11:
                save.OptionsListAccount[274] = 0
                save.OptionsListAccount[290] = 0
                save.OptionsListAccount[291] = 0
                save.OptionsListAccount[292] = 0
                save.OptionsListAccount[293] = 0
                save.OptionsListAccount[294] = 0
                save.OptionsListAccount[295] = 0
            this._GenINFO[12] = 1
            this._GenINFO[13] = 1
        this.abortTweenNumber("_FishDisp")
        this._FishDisp = save.OptionsListAccount[267]
    if "c" in this._TRIGGEREDtext:
        this._DN1 = 17
        for index3 in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][index3] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][index3])
                this._UIinventory15On[floor(this._DN1)][index3] = 0
    if "d" in this._TRIGGEREDtext:
        this._UIinventory15[17] = []
        this._UIinventory15On[17] = []
        for n in range(8):
            this._UIinventory15[17].push(addImgInst("RooBonCover.png"))
            this._UIinventory15On[17].push(0)
            attachImageToActor(this._UIinventory15[17][n], this.actor, round(32
              + 160 * floor(n / 2)), round(413
              + 24 * (n - 2 * floor(n / 2))), 1)
            this._UIinventory15On[17][n] = 1
        for n in range(12):
            this._UIinventory15[17].push(addImgInst("Blank.png"))
            this._UIinventory15On[17].push(0)
        this._GenINFO[23] = []
        this._GenINFO[24] = []
        this._GenINFO[27] = []
    if "e" in this._TRIGGEREDtext:
        this._GenINFO[23] = []
        this._GenINFO[24] = []
        this._GenINFO[27] = []
        if save.OptionsListAccount[289] / Summoning("RooCatchREQ_S", 0, 0) > 1000000:
            this._GenINFO[25] = save.OptionsListAccount[289]
                / Summoning("RooCatchREQ_S", 0, 0)
        else:
            this._GenINFO[25] = floor(save.OptionsListAccount[289]
              / Summoning("RooCatchREQ_S", 0, 0))
        for index4 in range(round(min(12, max(2, min(7, 1 + pow(this._GenINFO[25], 0.5) + randomFloat())) + CustomLists.Owlz[22][6] * (save.OptionsListAccount[298] / (40 + save.OptionsListAccount[298])) / 100))):
            if randomFloat() < min(0.4, 0.1 + (Summoning("RooShinyLuck", 0, 0) / (10 + Summoning("RooShinyLuck", 0, 0)) * 0.1 + min(0.3, CustomLists.Owlz[27][6] * (save.OptionsListAccount[303] / (40 + save.OptionsListAccount[303])) / 100)))
                and index4 != 0:
                this._GenINFO[23].push(-1)
                if randomFloat() < 0.01:
                    this._GenINFO[24].push(10)
                elif randomFloat() < 0.1:
                    this._GenINFO[24].push(5)
                elif randomFloat() < 0.2:
                    this._GenINFO[24].push(4)
                elif randomFloat() < 0.35:
                    this._GenINFO[24].push(3)
                else:
                    this._GenINFO[24].push(2)
                this._DL1 = ["2", "3", "4", "5", "10"]
                this._UIinventory15[17][index4
                  + 8] = addImgInst("RooMulti"
                  + this._DL1.indexOf(str(this._GenINFO[24][index4]))
                  + ".png")
            else:
                this._DN1 = 0
                for index5 in range(5):
                    if not (randomFloat() < 0.28 - 0.032 * index5 + (0.24 - 0.031 * index5) * (Summoning("RooShinyLuck", 0, 0) / (10 + Summoning("RooShinyLuck", 0, 0)))):
                        break
                    this._DN1 = index5 + 1
                this._GenINFO[23].push(min(5, round(this._DN1)))
                this._GenINFO[24].push(randomFloatBetween(1, 3)
                  * max(1, pow(this._GenINFO[25], 0.85)))
                this._UIinventory15[17][index4
                  + 8] = addImgInst("RooFishS" + this._GenINFO[23][index4] + ".png")
    if "f" in this._TRIGGEREDtext:
        this._DN1 = 17
        for index6 in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][index6] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][index6])
                this._UIinventory15On[floor(this._DN1)][index6] = 0
    if "g" in this._TRIGGEREDtext:
        this._UIinventory15[17] = []
        this._UIinventory15On[17] = []
        for n in range(8):
            this._UIinventory15[17].push(addImgInst("RooBonCover.png"))
            this._UIinventory15On[17].push(0)
            attachImageToActor(this._UIinventory15[17][n], this.actor, round(32
              + 160 * floor(n / 2)), round(413
              + 24 * (n - 2 * floor(n / 2))), 1)
            this._UIinventory15On[17][n] = 1
        for n in range(floor(min(round(3 + 2 * Summoning("RooMegafeather", 2, 0)), 5))):
            this._UIinventory15[17].push(addImgInst("RooReset" + n + ".png"))
            this._UIinventory15On[17].push(0)
            GrowImgInstREAL(this._UIinventory15[17][n + 8], 1, 1, 1, "OriginCentered")
            attachImageToActor(this._UIinventory15[17][n
              + 8], this.actor, round(30 + 128 * floor(n)), 414, 1)
            this._UIinventory15On[17][n + 8] = 1
    if "h" in this._TRIGGEREDtext:
        this._DN1 = StringTools.replace(this._TRIGGEREDtext, "h", "")
        if save.OptionsListAccount[296] >= Summoning("RooCost_T", this._DN1, 0):
            save.OptionsListAccount[296] -= Summoning("RooCost_T", this._DN1, 0)
            save.OptionsListAccount[floor(297
              + this._DN1)] = round(save.OptionsListAccount[floor(297 + this._DN1)]
              + 1)
    if "i" == this._TRIGGEREDtext:
        i = 0
        while i < 1000:
            n = [i++]
            runLater(10 * n[0], this.actor) with t = n given i:
                this._DN1 = 6 + 1.75 * (t[0] - 200 * floor(t[0] / 200))
                i = 87 + 68 * floor(t[0] / 200)
                n = 22
                    * Trigg("sin", 0, 30) + 5
                    * Trigg("sin", 0.6, 13)
                this._DN2 = i + n
                if this._UIinventory15On[68][1] == 1:
                    removeImage(this._UIinventory15[68][1])
                clearImageUsingMask(
                    this._GenINFO[212][52],
                    getExternalImage("Circle.png"), floor(this._DN1), floor(this._DN2)
                )
                this._UIinventory15[68][1] = new BitmapWrapper(new Bitmap(this._GenINFO[212][52]))
                attachImageToActor(this._UIinventory15[68][1], this.actor, 235, 26, 1)
                this._UIinventory15On[68][1] = 1
                if this._GenINFO[216][0] < 0
                    and round(floor(this._DN1 / 16) + 24 * floor(this._DN2 / 16)) not in this._GenINFO[217]
                    and DistanceEqn(this._DN1, this._DN2, this._GenINFO[216][1], this._GenINFO[216][2]) > 9:
                    PlaySound("aScratch")
                    this._GenINFO[216][0] = randomInt(14, 16)
                    this._GenINFO[216][1] = getMouseX()
                    this._GenINFO[216][2] = getMouseY()
                this._GenINFO[217].push(round(floor(this._DN1 / 16)
                  + 24 * floor(this._DN2 / 16)))
                for n in range(25):
                    if this._DN1 > 36 + 71 * (n - 5 * floor(n / 5))
                        and this._DN1 < 66 + 71 * (n - 5 * floor(n / 5))
                        and this._DN2 > 83 + 68 * floor(n / 5)
                        and this._DN2 < 113 + 68 * floor(n / 5)
                        and this._GenINFO[212][round(25 + n)] == 0:
                        this._GenINFO[212][round(25 + n)] = 1
                        if str(this._GenINFO[212][n]) in "012":
                            PlaySound("aDing2")
                        elif str(this._GenINFO[212][n]) in "378":
                            PlaySound("aDing")
                        elif str(this._GenINFO[212][n]) in "4569":
                            PlaySound("aDing3")
    if "j" == this._TRIGGEREDtext:
        this._GenINFO[225] = 0.7
        runLater(2000, this.actor):
            this._GenINFO[225] = 0
        if this._GenINFO[227] >= 27:
            this._DN4 = 0
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 10)
            GiveItem(
                "EquipmentNametag41", 1,
                new StringMap()
            )
            ActionBlock("GiveCookRibbon", "none", 16, 0)
            PlaySound("Comp_PetWin3")
        elif this._GenINFO[227] >= 24:
            this._DN4 = 1
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 7)
            GiveItem(
                "EquipmentNametag21", 1,
                new StringMap()
            )
            ActionBlock("GiveCookRibbon", "none", 14, 0)
            PlaySound("Comp_PetWin2")
        elif this._GenINFO[227] >= 20:
            this._DN4 = 2
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 4)
            GiveItem(
                "Quest120", 2,
                new StringMap()
            )
            ActionBlock("GiveCookRibbon", "none", 13, 0)
            PlaySound("Comp_PetWin2")
        elif this._GenINFO[227] >= 15:
            this._DN4 = 3
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 3)
            GiveItem(
                "Quest120", 1,
                new StringMap()
            )
            PlaySound("Comp_NewPet5")
        elif this._GenINFO[227] >= 9:
            this._DN4 = 4
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 2)
            save.OptionsListAccount[75] = round(save.OptionsListAccount[75] + 2000)
            PlaySound("Comp_NewPet3")
        else:
            this._DN4 = 5
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 1)
            PlaySound("Comp_NewPet1")
        setYForImage(this._UIinventory15[53][3], round(131 + 50 * this._DN4))
        this._UIinventory15[53][3].set_alpha(1)
        fadeImageTo(this._UIinventory15[53][3], 0, 5, Easing.expoIn)
    if "k" == this._TRIGGEREDtext:
        this._DN1 = 79
        for n in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][n] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][n])
                this._UIinventory15On[floor(this._DN1)][n] = 0
        this._UIinventory15[79] = []
        this._UIinventory15On[79] = []
        this._DRI = 0
        for n in range(len(str(save.OptionsListAccount[311]))):
            this._DN1 = save.Number2Letter.indexOf(str(save.OptionsListAccount[311]).charAt(n))
            if this._DN1 >= 0:
                this._UIinventory15[79].push(addImgInst("EventShopBuy"
                  + this._DN1 + ".png"))
                this._UIinventory15On[79].push(0)
                GrowImgInstREAL(this._UIinventory15[79][floor(this._DRI)], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory15[79][floor(this._DRI)], this.actor, 0, 0, 1)
                this._UIinventory15On[79][floor(this._DRI)] = 1
                this._UIinventory15[79][floor(this._DRI)].set_alpha(0)
                this._DRI = round(this._DRI + 1)
    if "l" == this._TRIGGEREDtext:
        this._GenINFO[255] = 2
        runLater(2000, this.actor):
            this._GenINFO[255] = 0
        if len(this._GenINFO[271]) >= 35:
            this._DN4 = 0
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 10)
            save.OptionsListAccount[324] = round(save.OptionsListAccount[324] + 5)
            GiveItem(
                "EquipmentNametag42", 1,
                new StringMap()
            )
            PlaySound("Comp_PetWin3")
        elif len(this._GenINFO[271]) >= 28:
            this._DN4 = 1
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 7)
            save.OptionsListAccount[324] = round(save.OptionsListAccount[324] + 2)
            GiveItem(
                "Quest120", 2,
                new StringMap()
            )
            PlaySound("Comp_PetWin2")
        elif len(this._GenINFO[271]) >= 20:
            this._DN4 = 2
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 4)
            save.OptionsListAccount[324] = round(save.OptionsListAccount[324] + 1)
            GiveItem(
                "Quest120", 1,
                new StringMap()
            )
            PlaySound("Comp_PetWin2")
        elif len(this._GenINFO[271]) >= 13:
            this._DN4 = 3
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 3)
            GiveItem(
                "Quest112", 12,
                new StringMap()
            )
            PlaySound("Comp_NewPet5")
        elif len(this._GenINFO[271]) >= 8:
            this._DN4 = 4
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 2)
            GiveItem(
                "GfoodcouponS", 2500,
                new StringMap()
            )
            PlaySound("Comp_NewPet3")
        else:
            this._DN4 = 5
            save.OptionsListAccount[310] = round(save.OptionsListAccount[310] + 1)
            GiveItem(
                "GfoodcouponS", 1000,
                new StringMap()
            )
            PlaySound("Comp_NewPet1")
        setYForImage(this._UIinventory15[53][3], round(131 + 50 * this._DN4))
        this._UIinventory15[53][3].set_alpha(1)
        fadeImageTo(this._UIinventory15[53][3], 0, 5, Easing.expoIn)
```

**Uses:** `ActionBlock`, `AdjustImgInst`, `DistanceEqn`, `GiveItem`, `GrowImgInstREAL`, `Holes`, `IsXYmouseWithinBounds`, `PlaySound`, `Summoning`, `Trigg`, `_customEvent_CavernStuffz`, `_customEvent_HoleStuffz`, `abortTweenNumber`, `addImgInst`, `charAt`, `doOnUpdate`, `indexOf`, `push`, `set_alpha`, `set_rotation`, `tween`  
**Reads:** `CustomLists`, `GetPlayersUsernames`, `Holes`, `MenuType2`, `NONdummies`, `Number2Letter`, `OptionsListAccount`, `UserInfo`  

### _event_

**Tables:** `NinjaInfo[39][*]`

```python
NinjaInfo_entry = str(CustomLists.NinjaInfo[39][round(2
  * this._GenINFO[38][floor(this._GenINFO[39])])])
if this.wrapper.enabled:
    if save.MenuType2 == 66:
        if IsXYmouseWithinBounds(19, 514, 60, 370) == 1:
            if IsXYmouseWithinBounds(25, 504, 129, 307) == 1:
                this._DN1 = min(3, floor((getMouseY() - 129) / 61 + 1))
                if save.OptionsListAccount[308] == 0 and this._GenINFO[35] == 0:
                    if this._GenINFO[32] == this._DN1:
                        this._GenINFO[32] = 0
                        this._UIinventory15[22].set_alpha(0)
                    else:
                        this._GenINFO[32] = this._DN1
                    if this._GenINFO[32] != this._GenINFO[33]:
                        this._GenINFO[33] = this._GenINFO[32]
                        AdjustImgInst("width", this._UIinventory15[22], 25)
                        AdjustImgInst("height", this._UIinventory15[22], 25)
                        GrowImgInstREAL(this._UIinventory15[22], 100, 100, 0.6, "Bounce Out")
            if IsXYmouseWithinBounds(213, 314, 307, 348) == 1
                and save.OptionsListAccount[308] == 0
                and this._GenINFO[32] != 0
                and this._GenINFO[35] == 0:
                save.OptionsListAccount[308] = this._GenINFO[32]
                save.OptionsListAccount[309] = floor((save.TimeAway.GlobalTime
                  + this._GenINFO[37]) / 604800)
                FirebaseStorage.sendUserVote(round(this._GenINFO[31][round(this._GenINFO[32])]))
                GrowImgInstREAL(this._UIinventory15[22], 250, 250, 0.5, "Normal Out")
                runLater(900, this.actor) given t:
                    if this._UIinventory15On[22] == 1:
                        GrowImgInstREAL(this._UIinventory15[22], 100, 100, 0.4, "Strong In")
                        runLater(400, this.actor) given t:
                            if this._UIinventory15On[22] == 1:
                                t = 0
                                while t < 13:
                                    t += 1
                                    save.DummyPixelType = 10
                                    save.DummyNumber = randomInt(65, 85)
                                    createRecycledActor(
                                        getActorType(38), 473
                                          + randomInt(-15, 15), round(100
                                          + randomInt(-20, 0)
                                          + 61 * this._GenINFO[32]), 0
                                    )
                            runLater(10, this.actor):
                                if this._UIinventory15On[23][0] == 1:
                                    GrowImgInstREAL(this._UIinventory15[23][0], -100
                                      * round(294 * max(0, min(1, 1 - this._GenINFO[34][0] / 100))), 100, 0.7, "Normal Out")
                            runLater(120, this.actor):
                                if this._UIinventory15On[23][1] == 1:
                                    GrowImgInstREAL(this._UIinventory15[23][1], -100
                                      * round(294 * max(0, min(1, 1 - this._GenINFO[34][1] / 100))), 100, 0.7, "Normal Out")
                            runLater(230, this.actor):
                                if this._UIinventory15On[23][2] == 1:
                                    GrowImgInstREAL(this._UIinventory15[23][2], -100
                                      * round(294 * max(0, min(1, 1 - this._GenINFO[34][2] / 100))), 100, 0.7, "Normal Out")
        elif IsXYmouseWithinBounds(242 - getScreenX(), 330 - getScreenX(), 368, 427) == 0:
            save.MenuType2 = 0
            save.BlockMovement = 1
    if save.MenuType2 == 67:
        this._DN1 = this._UIinventory15[26].get_x() / Engine.SCALE
        this._DN2 = this._UIinventory15[26].get_y() / Engine.SCALE
        if IsXYmouseWithinBounds(this._DN1 - 307 * this._GenINFO[245], this._DN1 + 570, this._DN2 - 100, this._DN2 + 353) == 1:
            if IsXYmouseWithinBounds(this._DN1 + 14, this._DN1 + 549, this._DN2 + 96, this._DN2 + 248) == 1:
                this._DN1 = min(
                    11,
                    round(
                        4 * this._GenINFO[219]
                        + floor((getMouseX() - (this._DN1 + 12)) / 275)
                        + 2 * floor((getMouseY() - (this._DN2 + 92)) / 84)
                    )
                )
                this._GenINFO[39] = if this._GenINFO[39] == this._DN1 then -1 else this._DN1
            elif IsXYmouseWithinBounds(this._DN1 + 474, this._DN1 + 555, this._DN2 + 259, this._DN2 + 300) == 1
                and this._GenINFO[39] != -1:
                if str(save.Number2Letter[floor(this._GenINFO[38][floor(this._GenINFO[39])])]) not in str(save.OptionsListAccount[311])
                    and save.OptionsListAccount[310] >= CustomLists.NinjaInfo[39][round(1 + 2 * this._GenINFO[38][floor(this._GenINFO[39])])]:
                    save.OptionsListAccount[311] += str(save.Number2Letter[floor(this._GenINFO[38][floor(this._GenINFO[39])])])
                    save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                      - CustomLists.NinjaInfo[39][round(1
                      + 2 * this._GenINFO[38][floor(this._GenINFO[39])])])
                    if "storage_chest" in NinjaInfo_entry:
                        save.DummyText3 = "KillDialogueEarly"
                        save.DummyNumber = 15
                        save.DummyText = str(DialogueETC("Lava_Flame2", "You_can_never_go_wrong_with_more_storage!_You'll_need_to_leave_town_and_re_enter_for_those_slots_to_take_affect_though..._go_do_that_now_why_don't_ya?", getScreenX()
                          + 20, getScreenY() + 20))
                    if "Items_Backpack" in NinjaInfo_entry:
                        save.DummyText3 = "KillDialogueEarly"
                        save.DummyNumber = 15
                        save.DummyText = str(DialogueETC("Lava_Flame2", "More_Item_space_eh?_I_thought_the_cap_was_80,_when_did_that_get_raised?_You'll_need_to_re_enter_town_for_those_to_take_effect_though...", getScreenX()
                          + 20, getScreenY() + 20))
                    if "6_Star_Cardifiers" in NinjaInfo_entry:
                        save.OptionsListAccount[602] = round(save.OptionsListAccount[602]
                          + 8)
                    this._TRIGGEREDtext = "k"
                    this._customEvent_OwlStuffz()
            elif IsXYmouseWithinBounds(this._DN1 + 211, this._DN1 + 371, this._DN2 + 300, this._DN2 + 340) == 1:
                if this._GenINFO[245] == 0 and this._UIinventory15[78].get_alpha() == 0:
                    this._GenINFO[245] = 1
                    this._TRIGGEREDtext = "k"
                    this._customEvent_OwlStuffz()
                    fadeImageTo(this._UIinventory15[78], 1, 0.5, Easing.linear)
                    moveImageTo(this._UIinventory15[78], 6, 15, 0.5, Easing.quadOut)
                elif this._GenINFO[245] == 1
                    and this._UIinventory15[78].get_alpha() == 1:
                    this._GenINFO[245] = 0
                    fadeImageTo(this._UIinventory15[78], 0, 0.5, Easing.linear)
                    moveImageTo(this._UIinventory15[78], 18, 15, 0.5, Easing.quadOut)
            if IsXYmouseWithinBounds(this._DN1 + 345, this._DN1 + 553, this._DN2 + -70, this._DN2) == 1:
                this._DN1 = 0
                if str(save.Number2Letter[floor(this._GenINFO[38][0])]) in str(save.OptionsListAccount[311]):
                    this._DN1 = round(this._DN1 + 1)
                if str(save.Number2Letter[floor(this._GenINFO[38][1])]) in str(save.OptionsListAccount[311]):
                    this._DN1 = round(this._DN1 + 1)
                if str(save.Number2Letter[floor(this._GenINFO[38][2])]) in str(save.OptionsListAccount[311]):
                    this._DN1 = round(this._DN1 + 1)
                if str(save.Number2Letter[floor(this._GenINFO[38][3])]) in str(save.OptionsListAccount[311]):
                    this._DN1 = round(this._DN1 + 1)
                if this._DN1 == 4:
                    this._GenINFO[219] = if this._GenINFO[219] == 1 then 0 else 1
                    this._GenINFO[39] = -1
                    for index in range(4):
                        if this._UIinventory15On[27][index] == 1:
                            removeImage(this._UIinventory15[27][index])
                        this._UIinventory15[27][index] = addImgInst("EventShopBuy"
                          + this._GenINFO[38][round(index + 4 * this._GenINFO[219])]
                          + ".png")
                        GrowImgInstREAL(this._UIinventory15[27][index], 1, 1, 1, "OriginCentered")
                        AdjustImgInst("width", this._UIinventory15[27][index], 200)
                        AdjustImgInst("height", this._UIinventory15[27][index], 200)
                        attachImageToActor(this._UIinventory15[27][index], this.actor, round(343
                          + 274 * (index - 2 * floor(index / 2))), round(this._DN2
                          + 113 + 84 * floor(index / 2)), 1)
                        this._UIinventory15On[27][index] = 1
            if IsXYmouseWithinBounds(this._DN1 + 45, this._DN1 + 253, this._DN2 + -70, this._DN2) == 1:
                this._DN1 = 0
                if str(save.Number2Letter[floor(this._GenINFO[38][4])]) in str(save.OptionsListAccount[311]):
                    this._DN1 = round(this._DN1 + 1)
                if str(save.Number2Letter[floor(this._GenINFO[38][5])]) in str(save.OptionsListAccount[311]):
                    this._DN1 = round(this._DN1 + 1)
                if str(save.Number2Letter[floor(this._GenINFO[38][6])]) in str(save.OptionsListAccount[311]):
                    this._DN1 = round(this._DN1 + 1)
                if str(save.Number2Letter[floor(this._GenINFO[38][7])]) in str(save.OptionsListAccount[311]):
                    this._DN1 = round(this._DN1 + 1)
                if this._DN1 == 4:
                    this._GenINFO[219] = if this._GenINFO[219] == 2 then 0 else 2
                    this._GenINFO[39] = -1
                    for index2 in range(4):
                        if this._UIinventory15On[27][index2] == 1:
                            removeImage(this._UIinventory15[27][index2])
                        this._UIinventory15[27][index2] = addImgInst("EventShopBuy"
                          + this._GenINFO[38][round(index2 + 4 * this._GenINFO[219])]
                          + ".png")
                        GrowImgInstREAL(this._UIinventory15[27][index2], 1, 1, 1, "OriginCentered")
                        AdjustImgInst("width", this._UIinventory15[27][index2], 200)
                        AdjustImgInst("height", this._UIinventory15[27][index2], 200)
                        attachImageToActor(this._UIinventory15[27][index2], this.actor, round(343
                          + 274 * (index2 - 2 * floor(index2 / 2))), round(this._DN2
                          + 113 + 84 * floor(index2 / 2)), 1)
                        this._UIinventory15On[27][index2] = 1
        else:
            runLater(20, this.actor):
                this._GenINFO[39] = -1
                save.MenuType2 = 0
```

**Uses:** `AdjustImgInst`, `DialogueETC`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `_customEvent_OwlStuffz`, `addImgInst`, `get_alpha`, `get_x`, `get_y`, `set_alpha`  
**Reads:** `BlockMovement`, `CustomLists`, `DummyNumber`, `DummyPixelType`, `DummyText`, `DummyText3`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `TimeAway`  

### _event_10

**Inputs:** `graphics`, `t`, `i`

**Tables:** `HolesInfo[29][0]`, `HolesInfo[32][*]`, `HolesInfo[34]`, `HolesInfo[34][*]`, `HolesInfo[62][*]`, `HolesInfo[65][*]`, `HolesInfo[67][*]`, `HolesInfo[71][*]`

```python
JarCollectibleBonus_entry = str(CustomLists.HolesInfo[67 = JarCollectibleBonus][floor(this._GenINFO[179])])
if this.wrapper.enabled and save.CurrentMap == 216:
    t = save.OtherPlayers
    i = str(save.UserInfo[0])
    if t[i].getY() > 500:
        if save.MenuType2 == 69
            and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 14:
            graphics.setFont(getFont(151))
            graphics.drawString(
                "THE_TEMPLE",
                round(487 - graphics.font.getTextWidth("THE_TEMPLE")
                  / Engine.SCALE / 2), 33
            )
            graphics.setFont(getFont(259))
            this._DT1 = "SANCTUM_" + round(save.Holes[11][55] + 1)
            graphics.drawString(
                this._DT1,
                round(487 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 52
            )
            graphics.setFont(getFont(652))
            this._DT1 = "言" + save.Holes[7][14] + "本"
            graphics.drawString(
                this._DT1,
                round(487 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 182
            )
            for index in range(3):
                if Holes("CanWeAffordTemple", index, 0) == 1:
                    graphics.alpha = 1
                else:
                    graphics.alpha = 0.5
                this._DT3 = "蘑藏薯"
                graphics.setFont(getFont(137))
                graphics.drawString("虎", round(303 + 124 * index), 74)
                graphics.drawString(
                    this._DT3.charAt(index),
                    round(363 - graphics.font.getTextWidth(this._DT3.charAt(index))
                      / Engine.SCALE / 2 + 124
                      * index), 80
                )
                graphics.drawString(
                    "Cost:"
                    + CommaNotation(Holes("TempleTorchCost", index, 0))
                    + "藤", round(
                        363
                        - graphics.font.getTextWidth(
                            "Cost:"
                            + CommaNotation(Holes("TempleTorchCost", index, 0)) + "藤"
                        ) / Engine.SCALE / 2 + 124 * index
                    ), 100
                )
                graphics.setFont(getFont(109))
                this._DT3 = if index == 0 then round(100
                  * Holes("TempleTorchBonuses", index, 0))
                    / 100 + "x_chance|for_Search" else if index == 1
                    then NotateNumber(
                        100
                        * min(1, Holes("TempleTorchBonuses", index, 0)), "Small"
                    ) + "%_Chance_to|awaken_Centurion"
                    else round(Holes("TempleTorchBonuses", index, 0))
                      + "%_Faster|Golem_Respawn"
                graphics.drawString(
                    str(this._DT3.split("|")[0]),
                    round(363 - graphics.font.getTextWidth(str(this._DT3.split("|")[0]))
                      / Engine.SCALE / 2 + 124
                      * index), 117
                )
                graphics.drawString(
                    str(this._DT3.split("|")[1]),
                    round(363 - graphics.font.getTextWidth(str(this._DT3.split("|")[1]))
                      / Engine.SCALE / 2 + 124
                      * index), 134
                )
            graphics.alpha = 1
        if save.MenuType2 == 69
            and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 13:
            graphics.setFont(getFont(707))
            this._DT3 = "雇,雕,雏,雅,雄,难"
            if this._GenINFO[191] >= 0:
                this._DT1 = str(str(CustomLists.HolesInfo[71 = GambitBonuses][floor(this._GenINFO[191])]).split("|")[2])
                this._DT1 = StringTools.replace(this._DT1, "$", str(Holes("Gambit_SummoningDoublersLeft", 0, 0)))
                this._DL1 = []
                this._DL1.push(220)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                graphics.setFont(getFont(223))
                for index2 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index2]),
                        round(476 - graphics.font.getTextWidth(str(this._DL2[index2]))
                          / Engine.SCALE / 2), round(59
                          - 9 * (len(this._DL2) - 1)
                          + 18 * index2)
                    )
            elif this._GenINFO[188] >= 0 and this._GenINFO[192] == 0:
                graphics.setFont(getFont(707))
                graphics.drawString(str(this._DT3.split(",")[floor(this._GenINFO[188])]), 360, 22)
                if save.Holes[11][64] == 1:
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        "Challenge_again_tomorrow:",
                        round(round(476 - graphics.font.getTextWidth("Challenge_again_tomorrow:")
                          / Engine.SCALE / 2)), 71
                    )
                    this._DT1 = str(TimerDisplay(save.TimeAway.ShopRestock))
                    graphics.drawString(
                        this._DT1,
                        round(round(476 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)), 90
                    )
                else:
                    graphics.drawString("M", 423, 75)
            elif this._GenINFO[192] == 1:
                graphics.setFont(getFont(109))
                graphics.drawString(
                    "You_get_100_PTS/sec_survived,",
                    round(round(476 - graphics.font.getTextWidth("You_get_100_PTS/sec_survived,")
                      / Engine.SCALE / 2)), 26
                )
                graphics.drawString(
                    "an_extra_+300_PTS_every_10_sec,",
                    round(round(476 - graphics.font.getTextWidth("an_extra_+300_PTS_every_10_sec,")
                      / Engine.SCALE / 2)), 43
                )
                graphics.drawString(
                    "and_+1000_PTS_every_1_min.",
                    round(round(476 - graphics.font.getTextWidth("and_+1000_PTS_every_1_min.")
                      / Engine.SCALE / 2)), 60
                )
                graphics.drawString(
                    "Non-King_Gambits_are_worth_2x",
                    round(round(476 - graphics.font.getTextWidth("Non-King_Gambits_are_worth_2x")
                      / Engine.SCALE / 2)), 88
                )
            else:
                graphics.setFont(getFont(472))
                graphics.drawString(
                    "Select_a",
                    round(round(476 - graphics.font.getTextWidth("Select_a")
                      / Engine.SCALE / 2)), 40
                )
                graphics.drawString(
                    "Gambit_Challenge_below...",
                    round(round(476 - graphics.font.getTextWidth("Gambit_Challenge_below...")
                      / Engine.SCALE / 2)), 61
                )
            for i in range(6):
                if Holes("GambitChallengeUnlocked", i, 0) == 1:
                    graphics.setFont(getFont(707))
                    this._DT3 = "349,74,211,450,570,672"
                    this._DT2 = "-156,-50,-76,-90,-40,-22"
                    graphics.drawString(
                        "N",
                        round(round(126 + this._DT3.split(",")[i])
                          - graphics.font.getTextWidth("N")
                          / Engine.SCALE / 2),
                        round(round(766 - getScreenY() + this._DT2.split(",")[i]))
                    )
                    graphics.setFont(FontyType("Gambit", i, 0))
                    if save.Holes[11][round(i + 65)] < 60:
                        this._DT1 = floor(10 * save.Holes[11][round(i + 65)])
                          / 10 + "sec"
                    else:
                        this._DT1 = floor(save.Holes[11][round(i
                          + 65)] / 60) + "min_" + floor(10
                          * (save.Holes[11][round(i + 65)]
                          - 60 * floor(save.Holes[11][round(i + 65)] / 60)))
                          / 10 + "sec"
                    if this._GenINFO[192] == 1:
                        this._DT1 = str(CommaNotation(Holes("GambitPts", i, 0)))
                    graphics.drawString(
                        this._DT1,
                        round(round(126 + this._DT3.split(",")[i])
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2),
                        round(round(780 + 3 * Trigg("sin", 0.71 * i, 1.5)
                          - getScreenY() + this._DT2.split(",")[i]))
                    )
            if this._GenINFO[192] == 1:
                graphics.setFont(getFont(707))
                graphics.drawString("O", 529, 3)
            graphics.setFont(getFont(652))
            this._DT1 = "言" + save.Holes[7][13] + "本"
            graphics.drawString(
                this._DT1,
                round(477 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 107
            )
            graphics.alpha = 0.6
            graphics.setFont(getFont(109))
            this._DT1 = "Base_Points_from_Survival_Time:"
              + CommaNotation(Holes("GambitPts", 99, 0))
            graphics.drawString(
                this._DT1,
                round(174 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 4
            )
            graphics.setFont(getFont(109))
            this._DT1 = "PTS_Multi:" + StringTools.replace(
                str(NotateNumber(Holes("GambitPTSmulti", 0, 0), "MultiplierInfo")), "#", "x"
            )
            graphics.drawString(
                this._DT1,
                round(174 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 17
            )
            graphics.alpha = 1
            graphics.setFont(getFont(472))
            this._DT1 = "Total_Points:temp" + CommaNotation(Holes("GambitPts", 777, 0))
            graphics.drawString(
                this._DT1,
                round(174 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 34
            )
            for i in range(19):
                if Holes("GambitPts", 777, 0) >= Holes("GambitPtsREQ", i, 0):
                    graphics.setFont(getFont(652))
                    this._DT1 = str(str(CustomLists.HolesInfo[71 = GambitBonuses][i]).split("|")[3])
                    this._DT1 = StringTools.replace(this._DT1, "{", str(floor(Holes("GambitBonuses", i, 0))))
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        StringTools.replace(
                            str(NotateNumber(1 + floor(Holes("GambitBonuses", i, 0))
                              / 100, "MultiplierInfo")), "#", "而"
                        )
                    )
                else:
                    graphics.alpha = (50 + 13 * Trigg("sin", 0.81 * i, 2.5)) / 100
                    graphics.setFont(getFont(651))
                    this._DT1 = CommaNotation(Holes("GambitPtsREQ", i, 0))
                      + "_PTS_NEEDED_TO_UNLOCK..."
                if i < 8:
                    graphics.drawString(this._DT1, 27, round(56 + 17 * i))
                else:
                    graphics.drawString(this._DT1, 633, round(4 + 17 * (i - 8)))
                graphics.alpha = 1
        if save.MenuType2 == 69
            and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 10:
            graphics.setFont(getFont(151))
            graphics.drawString("THE_JAR", 447, 5)
            graphics.setFont(getFont(707))
            if len(save.Jars) == 0:
                graphics.alpha = 0.5
            elif Holes("CanWeBreakAll", 0, 0) == 1:
                graphics.alpha = 0
            graphics.drawString("B", 358, 3)
            graphics.alpha = 1
            graphics.setFont(getFont(652))
            this._DT1 = "言" + save.Holes[7][10] + "本"
            graphics.drawString(
                this._DT1,
                round(479 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 192
            )
            for i in range(3):
                this._DRI = i
                graphics.setFont(getFont(707))
                if Holes("JarProductionSlots", 0, 0) > i:
                    if this._GenINFO[180] == 0:
                        this._DT1 = str(save.Number2Letter[round(save.Holes[25][i]
                          + 1)])
                        graphics.drawString(this._DT1, 383, round(20 + 57 * i))
                    else:
                        graphics.setFont(getFont(707))
                        graphics.drawString("E", 387, round(62 + 57 * i))
                        this._DT1 = str(CustomLists.HolesInfo[65][floor(save.Holes[25][i])])
                        if save.Holes[25][i] == 1:
                            if floor(100 * Holes("JarOpalChance", 0, 0)) >= 10:
                                this._DT1 = StringTools.replace(this._DT1, "{", str(floor(100
                                  * Holes("JarOpalChance", 0, 0))))
                            else:
                                this._DT1 = StringTools.replace(
                                    this._DT1, "{",
                                    str(NotateNumber(100
                                      * Holes("JarOpalChance", 0, 0), "Small"))
                                )
                        if save.Holes[25][i] == 2:
                            if floor(100 * Holes("JarNewCollectibleChance", 0, 0)) >= 10:
                                this._DT1 = StringTools.replace(this._DT1, "{", str(floor(100
                                  * Holes("JarNewCollectibleChance", 0, 0))))
                            else:
                                this._DT1 = StringTools.replace(
                                    this._DT1, "{",
                                    str(NotateNumber(100
                                      * Holes("JarNewCollectibleChance", 0, 0), "Small"))
                                )
                        if save.Holes[25][i] == 4:
                            if floor(100 * Holes("JarEnchantChance", 0, 0)) >= 10:
                                this._DT1 = StringTools.replace(this._DT1, "{", str(floor(100
                                  * Holes("JarEnchantChance", 0, 0))))
                            else:
                                this._DT1 = StringTools.replace(
                                    this._DT1, "{",
                                    str(NotateNumber(100
                                      * Holes("JarEnchantChance", 0, 0), "Small"))
                                )
                        this._DL1 = []
                        this._DL1.push(146)
                        this._DL1.push(0)
                        this._DL1.push("")
                        this._Fonto = getFont(109)
                        this._DL1.push(this._Fonto)
                        this._DL2 = linesofText(this._DT1, this._DL1)
                        graphics.setFont(getFont(109))
                        for index3 in range(len(this._DL2)):
                            graphics.drawString(
                                str(this._DL2[index3]),
                                round(480 - graphics.font.getTextWidth(str(this._DL2[index3]))
                                  / Engine.SCALE / 2), round(35
                                  - min(11, 8.5 * (len(this._DL2) - 1))
                                  + (17 * index3 + 57 * this._DRI))
                            )
                else:
                    this._DT1 = "A"
                    graphics.drawString(this._DT1, 369, round(23 + 57 * i))
                if Holes("JarProductionSlots", 0, 0) > i:
                    graphics.setFont(getFont(360))
                    if Holes("JarTypesOwned", 0, 0) >= 1:
                        this._DT1 = "<"
                        if save.Holes[25][i] == 0:
                            this._DT1 = "{"
                        graphics.drawString(this._DT1, 378, round(31 + 57 * i))
                        this._DT1 = ">"
                        if save.Holes[25][i] == Holes("JarTypesOwned", 0, 0):
                            this._DT1 = "}"
                        graphics.drawString(this._DT1, 562, round(31 + 57 * i))
                    if this._GenINFO[180] == 0:
                        graphics.setFont(getFont(80))
                        this._DT1 = floor(save.Holes[25][round(i + 3)])
                          + ("/" + ceil(Holes("JarProductionREQ", round(save.Holes[25][i]), 0)))
                        graphics.drawString(
                            this._DT1,
                            round(479 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(58
                              + 57 * i)
                        )
            graphics.setFont(getFont(675))
            this._Fonto = getFont(137)
            if Holes("CanWeAfford_Jar", 0, 0) == 0:
                this._Fonto = getFont(315)
                graphics.drawString("G", 303, 74)
            graphics.setFont(this._Fonto)
            this._DT1 = str(NotateNumber(Holes("JarNewJar_Cost", 0, 0), "TinyE"))
            graphics.drawString(
                this._DT1,
                round(263 - (this._Fonto.getTextWidth(this._DT1) / Engine.SCALE + 26)
                  / 2), 80
            )
            graphics.setFont(getFont(675))
            graphics.drawString(
                str(CustomLists.HolesInfo[29][0]).charAt(round(20
                  + save.Holes[11][37 = Jar types owned])),
                round(263 - (this._Fonto.getTextWidth(this._DT1)
                  / Engine.SCALE * -1 + 26)
                  / 2), 69
            )
            graphics.setFont(getFont(707))
            if save.Holes[11][37 = Jar types owned] >= 9:
                graphics.drawString("C", 16, 62)
            for i in range(40):
                this._DN2 = -1
                if i < 16:
                    this._DN2 = round(18 + 41 * (i - 8 * floor(i / 8)))
                    this._DN3 = round(110 + 41 * floor(i / 8))
                elif Holes("JarExtraUI", 2, 0) == 1:
                    this._DN2 = round(616 + 41 * (i - 8 * floor(i / 8)))
                    this._DN3 = round(66 + 41 * floor((i - 16) / 8))
                if save.Holes[24][i] >= 2 and this._DN2 != -1:
                    if save.Holes[24][i] < 6:
                        this._DT1 = "I"
                    elif save.Holes[24][i] < 21:
                        this._DT1 = "J"
                    else:
                        this._DT1 = "K"
                    graphics.drawString(this._DT1, round(this._DN2), round(this._DN3))
                if save.Holes[24][i] >= 1
                    and this._DN2 != -1
                    and save.Holes[11][62] == i:
                    graphics.drawString("Z", round(this._DN2 - 1), round(this._DN3 - 1))
            if this._GenINFO[179] != -1:
                graphics.drawString("DD", 59, 60)
                if save.Holes[24][floor(this._GenINFO[179])] < 2:
                    graphics.setFont(getFont(109))
                elif save.Holes[24][floor(this._GenINFO[179])] < 6:
                    graphics.setFont(getFont(352))
                elif save.Holes[24][floor(this._GenINFO[179])] < 21:
                    graphics.setFont(getFont(475))
                else:
                    graphics.setFont(getFont(223))
                if save.Holes[24][floor(this._GenINFO[179])] == 1:
                    this._DT1 = str(JarCollectibleBonus_entry.split("|")[0])
                else:
                    this._DT1 = JarCollectibleBonus_entry.split("|")[0]
                      + "temp({" + round(save.Holes[24][floor(this._GenINFO[179])] - 1)
                      + ")"
                    if save.Holes[24][floor(this._GenINFO[179])] >= 21:
                        this._DT1 = StringTools.replace(this._DT1, "{", "+")
                graphics.drawString(
                    this._DT1,
                    round(200 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 61
                )
                this._DT1 = StringTools.replace(str(JarCollectibleBonus_entry.split("|")[3]), "{", str(round(Holes("JarCollectibleBonus", this._GenINFO[179], 0))))
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + Holes("JarCollectibleBonus", this._GenINFO[179], 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                if this._GenINFO[179] == 0:
                    if Holes("JarRupieValue", 0, 0) < 1000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(Holes("JarRupieValue", 0, 0), "Small"))
                        )
                    elif Holes("JarRupieValue", 0, 0) < 1000000000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(CommaNotation(Holes("JarRupieValue", 0, 0)))
                        )
                    else:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(NotateNumber(Holes("JarRupieValue", 0, 0), "Big"))
                        )
                this._DL1 = []
                this._DL1.push(260)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                graphics.setFont(getFont(109))
                for index4 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index4]),
                        round(200 - graphics.font.getTextWidth(str(this._DL2[index4]))
                          / Engine.SCALE / 2), round(83
                          - 7 * (len(this._DL2) - 1)
                          + 17 * index4)
                    )
            if this._GenINFO[180] == 1:
                graphics.drawString("H", 530, 4)
            for i in range(10):
                if save.Holes[9][round(20 + i)] > 0:
                    graphics.setFont(getFont(675))
                    graphics.drawString(
                        str(CustomLists.HolesInfo[29][0]).charAt(round(20
                          + i)), round(55 * i + 268
                          * floor(i / 6) + 30), 3
                          + 4
                        * Trigg("sin", -0.14 * i, 1.3)
                    )
                    graphics.setFont(getFont(109))
                    this._DT1 = str(NotateNumber(save.Holes[9][round(20 + i)], "Big"))
                    graphics.drawString(
                        this._DT1,
                        round(42 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + (55 * i + 268 * floor(i / 6))), 36
                    )
            for i in range(2):
                if save.Holes[11][round(38 + i)] > 0:
                    graphics.setFont(getFont(707))
                    graphics.drawString(
                        "FG".charAt(i), round(55 * (10 + i) + 268 + 30), 3 + 4
                        * Trigg("sin", -0.14 * i, 1.3)
                    )
                    graphics.setFont(getFont(109))
                    this._DT1 = str(NotateNumber(save.Holes[11][round(38 + i)], "Big"))
                    graphics.drawString(
                        this._DT1,
                        round(42 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + (55 * (10 + i) + 268)), 36
                    )
        if this._GenINFO[55] == 1
            and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 9:
            graphics.alpha = round(100 * this._UIinventory15[51][2].get_alpha()) / 100
            for i in range(5):
                this._DN1 = -1
                if i == 0:
                    this._DN1 = this._GenINFO[131] + 1
                    this._DT1 = "Royal_Court_Case_议" + round(this._DN1)
                    save.Holes[11][74] = max(this._DN1, save.Holes[11][74])
                if i == 1:
                    this._DN1 = 1
                    this._DT1 = round(this._GenINFO[132]) + "_Mental_Health"
                if i == 2:
                    this._DN1 = 1
                    this._DT1 = CommaNotation(this._GenINFO[133]) + "_Court_Coins"
                if i == 3:
                    this._DN1 = 1
                    this._DT1 = round(this._GenINFO[134]) + "_Popularity"
                if i == 4:
                    if Holes("J_Dismissals", 0, 0) > 0:
                        this._DN1 = this._GenINFO[135]
                    this._DT1 = if this._DN1 == 1 then round(this._DN1)
                      + "_Dismissal" else round(this._DN1)
                      + "_Dismissals"
                graphics.setFont(getFont(675))
                if i == 0:
                    graphics.drawString("点", 15, round(15 + 22 * i))
                elif i == 4
                    and (Holes("J_Dismissals", 0, 0) > 0 or this._GenINFO[135] >= 1):
                    graphics.drawString("炸", 15, round(15 + 22 * i))
                if i != 4
                    or Holes("J_Dismissals", 0, 0) != 0
                    or this._GenINFO[135] >= 1:
                    graphics.setFont(getFont(109))
                    graphics.drawString(this._DT1, 39, round(21 + 22 * i))
            if this._GenINFO[140] > 0:
                graphics.setFont(getFont(324))
                graphics.drawString("酒", 231, 26)
                graphics.drawString(str(round(this._GenINFO[140])), 257, 30)
            if this._UIinventory15On[51][round(14 + len(str(RunCodeOfType("Justice_EnemyName"))) / 2)] == 1:
                graphics.setFont(getFont(109))
                graphics.alpha = round(min(100, 100
                  * this._UIinventory15[51][round(14
                  + len(str(RunCodeOfType("Justice_EnemyName")))
                  / 2)].get_alpha())) / 100
                this._DT1 = str(str(CustomLists.HolesInfo[62][floor(this._GenINFO[141])]).split("|")[1])
                if "{" in this._DT1:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(max(abs(RunCodeOfTypeXforThingY("JusticeAccept", "c")), abs(RunCodeOfTypeXforThingY("JusticeReject", "c"))))
                    )
                if "}" in this._DT1:
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        str(max(abs(RunCodeOfTypeXforThingY("JusticeAccept", "h")), abs(RunCodeOfTypeXforThingY("JusticeReject", "h"))))
                    )
                this._DL1 = []
                this._DL1.push(620)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                for index5 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index5]),
                        round(588 - graphics.font.getTextWidth(str(this._DL2[index5]))
                          / Engine.SCALE / 2), round(-9
                          * (len(this._DL2) - 1)
                          + 18 * index5 + 80)
                    )
            graphics.alpha = 1
            if this._UIinventory15On[51][10] == 1 and this._GenINFO[139] > 2.499:
                graphics.alpha = round(100 * this._UIinventory15[51][7].get_alpha())
                  / 100
                graphics.setFont(getFont(223))
                this._DT1 = "..._after_a_long_career_of_stress_and_uncertainty,_it_was_time_to_step_away."
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 68
                )
                graphics.alpha = round(this._UIinventory15[51][8].get_alpha() * 100)
                  / 100
                graphics.setFont(getFont(109))
                this._DT1 = "But_if_there's_one_thing_I_do_know_for_certain,_I_got_paid_VERY_well!"
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 95
                )
                graphics.alpha = round(this._UIinventory15[51][9].get_alpha()
                  / 1.5 * 100) / 100
                this._DT1 = "Select_one_of_the_bonuses_below"
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 126
                )
            if this._GenINFO[139] >= 2.5:
                graphics.alpha = round(100 * this._UIinventory15[51][13].get_alpha())
                  / 100
                graphics.setFont(getFont(324))
                graphics.drawString("酒", 236, 26)
                graphics.drawString(str(round(this._GenINFO[140])), 262, 30)
                graphics.setFont(getFont(675))
                graphics.drawString("S", 743, 21)
                graphics.setFont(getFont(109))
                this._DN4 = 0
                for i in range(11):
                    graphics.alpha = min(
                        round(100 * this._UIinventory15[51][13].get_alpha()), 90 + 10
                        * Trigg("sin", -0.05 * i, 1.1)
                    ) / 100
                    if this._DN4 < 12:
                        if i == 0:
                            this._DN1 = this._GenINFO[136][10]
                            this._DT1 = if this._DN1 == 1 then round(this._DN1)
                              + "_Opal" else round(this._DN1)
                              + "_Opals"
                        else:
                            this._DN1 = this._GenINFO[136][i - 1]
                            this._DT1 = "+" + round(this._DN1)
                              + "@Lv" + StringTools.replace(StringTools.replace(StringTools.replace(str(CustomLists.HolesInfo[32][round(i - 1 + 10)]), "|", "temp"), "+{%", ""), "}x", "")
                            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 190:
                                this._DT1 = this._DT1.substring(0, 27) + "..."
                        if this._DN1 > 0:
                            graphics.drawString(
                                this._DT1,
                                round(838 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), round(49
                                  + 18 * this._DN4)
                            )
                            this._DN4 += 1
                graphics.alpha = 1
                for i in range(3):
                    this._DRI = i
                    if this._UIinventory15On[51][round(10 + i)] == 1:
                        graphics.alpha = round(100
                          * this._UIinventory15[51][round(10 + i)].get_alpha())
                          / 100
                        this._DN1 = this._GenINFO[138][round(i + 3)]
                        this._DN2 = this._GenINFO[138][i]
                        this._DT1 = if this._DN2 == 10 then if this._DN1 < 2 then "+1_Opal" else "+"
                          + this._DN1 + "_Opals" else "+"
                          + round(this._DN1) + "@Lv"
                          + StringTools.replace(StringTools.replace(str(CustomLists.HolesInfo[32][floor(this._DN2 + 10)]), "+{%", ""), "}x", "")
                        graphics.setFont(getFont(223))
                        if this._GenINFO[138][round(i + 6)] == 1:
                            graphics.setFont(getFont(475))
                            this._DT1 = StringTools.replace(this._DT1, "+", "{")
                        this._DL2 = this._DT1.split("|")
                        for index6 in range(len(this._DL2)):
                            if "temp" == str(this._DL2[index6]).charAt(round(len(str(this._DL2[index6])) - 1)):
                                this._DL2[index6] = str(this._DL2[index6]).substring(0, len(str(this._DL2[index6])))
                            graphics.drawString(
                                str(this._DL2[index6]),
                                round(377 + 103 * this._DRI
                                  - graphics.font.getTextWidth(str(this._DL2[index6]))
                                  / Engine.SCALE / 2), round(15
                                  * index6 - 8.5 * (len(this._DL2) - 1)
                                  + 226)
                            )
                graphics.alpha = 1
        if this._GenINFO[55] == 1
            and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 3:
            graphics.alpha = round(100 * this._UIinventory15[50][0].get_alpha()) / 100
            for i in range(4): # walks save.Number2Letter[40..43]
                this._DN1 = -1
                if i == 0:
                    this._DN1 = this._GenINFO[76] + 1
                    this._DT1 = "Last_Stand_议" + round(this._DN1)
                    save.Holes[11][73] = max(this._DN1, save.Holes[11][73])
                if i == 1:
                    this._DN1 = 1
                    this._DT1 = CommaNotation(Holes("Bravery_MinDMG", 0, 0))
                      + "长" + CommaNotation(Holes("Bravery_MaxDMG", 0, 0))
                      + "_Damage"
                if i == 2:
                    if Holes("MaxRerolls", 0, 0) > 0:
                        this._DN1 = this._GenINFO[89]
                    this._DT1 = if this._DN1 == 1 then round(this._DN1)
                      + "_Re-Throw" else round(this._DN1)
                      + "_Re-Throws"
                if i == 3:
                    if Holes("MaxRevisions", 0, 0) > 0:
                        this._DN1 = this._GenINFO[90]
                    this._DT1 = round(this._DN1) + "_Retelling"
                if this._DN1 >= 0:
                    graphics.setFont(getFont(675))
                    graphics.drawString(
                        str(save.Number2Letter[round(40 + i)]), 15, round(15 + 22 * i)
                    )
                    graphics.setFont(getFont(109))
                    graphics.drawString(this._DT1, 39, round(21 + 22 * i))
            graphics.setFont(getFont(675))
            graphics.drawString("S", 743, 21)
            graphics.setFont(getFont(109))
            this._DN4 = 0
            for i in range(11):
                graphics.alpha = min(
                    round(100 * this._UIinventory15[50][0].get_alpha()), 90 + 10
                    * Trigg("sin", -0.05 * i, 1.1)
                ) / 100
                if this._DN4 < 6:
                    if i == 0:
                        this._DN1 = this._GenINFO[84][10]
                        this._DT1 = if this._DN1 == 1 then round(this._DN1)
                          + "_Opal" else round(this._DN1)
                          + "_Opals"
                    else:
                        this._DN1 = this._GenINFO[84][i - 1]
                        this._DT1 = "+" + round(this._DN1)
                          + "@Lv" + StringTools.replace(StringTools.replace(StringTools.replace(str(CustomLists.HolesInfo[32][i - 1]), "|", "temp"), "+{%", ""), "}x", "")
                        if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 190:
                            this._DT1 = this._DT1.substring(0, 27) + "..."
                    if this._DN1 > 0:
                        graphics.drawString(
                            this._DT1,
                            round(838 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(49
                              + 18 * this._DN4)
                        )
                        this._DN4 += 1
            graphics.alpha = 1
            graphics.alpha = round(100 * min(1, this._GenINFO[87][1])) / 100
            graphics.setFont(getFont(109))
            this._DT1 = "..._so_there_I_was,_face_to_face_with_a_creature_most_vile!"
            graphics.drawString(
                this._DT1,
                round(480 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 30
            )
            graphics.alpha = round(100 * min(1, this._GenINFO[87][3])) / 100
            graphics.setFont(getFont(472))
            this._DT1 = "Now_if_I_remember_correctly,_their_HP_was_at_least"
            this._DT2 = "<" + CommaNotation(Holes("Bravery_MonsterHP", 0, 0))
            graphics.drawString(
                this._DT1,
                round(
                    480
                    - (
                        graphics.font.getTextWidth(this._DT1) / Engine.SCALE
                        + getFont(473).getTextWidth(this._DT2) / Engine.SCALE
                    ) / 2
                ), 58
            )
            graphics.setFont(getFont(473))
            graphics.drawString(
                StringTools.replace(this._DT2, "<", ""),
                round(
                    507
                    - (
                        graphics.font.getTextWidth(this._DT2) / Engine.SCALE
                        - getFont(472).getTextWidth(this._DT1) / Engine.SCALE
                    ) / 2
                ), 58
            )
            graphics.drawString(
                "<",
                round(
                    486
                    - (
                        graphics.font.getTextWidth(this._DT2) / Engine.SCALE
                        - getFont(472).getTextWidth(this._DT1) / Engine.SCALE
                    ) / 2
                ), 57
            )
            graphics.alpha = round(100 * min(0.5, this._GenINFO[87][5])) / 100
            graphics.setFont(getFont(109))
            this._DT1 = "Can_you_guess_what_I_did_next?"
            graphics.drawString(
                this._DT1,
                round(480 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 88
            )
            if this._UIinventory15On[50][22] == 1:
                graphics.alpha = round(100 * this._UIinventory15[50][22].get_alpha())
                  / 100
                graphics.setFont(getFont(473))
                this._DT1 = str(CommaNotation(ceil(this._GenINFO[77])))
                graphics.drawString(
                    this._DT1,
                    round(499 - graphics.font.getTextWidth("<" + this._DT1)
                      / Engine.SCALE / 2), 110
                )
                graphics.drawString(
                    "<",
                    round(480 - graphics.font.getTextWidth("<" + this._DT1)
                      / Engine.SCALE / 2), 109
                )
                graphics.setFont(getFont(109))
                graphics.alpha = round(min(60, 100
                  * this._UIinventory15[50][22].get_alpha()))
                  / 100
                this._DT1 = str(CustomLists.HolesInfo[34][floor(min(this._GenINFO[76], len(CustomLists.HolesInfo[34])
                  - 1))])
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 80
                )
                graphics.alpha = 1
            graphics.setFont(getFont(336))
            for i in range(9):
                if this._UIinventory15On[50][round(13 + i)] == 1:
                    graphics.setFont(getFont(336))
                    graphics.alpha = round(100
                      * this._UIinventory15[50][round(13 + i)].get_alpha())
                      / 100
                    if i == this._GenINFO[88]
                        and this._GenINFO[79] > 1
                        and this._GenINFO[89] > 0
                        and this._GenINFO[86][i] > 1
                        and this._GenINFO[86][i] < 4:
                        graphics.alpha = 1
                    this._DN1 = this._GenINFO[83][i]
                      * pow(min(1, this._GenINFO[86][i]), this._GenINFO[86][round(9
                      + i)])
                    this._DT1 = if this._DN1 < 100000
                        then str(CommaNotation(this._DN1))
                        else str(NotateNumber(this._DN1, "Big"))
                    graphics.drawString(
                        this._DT1,
                        round(
                            480 - 51.5
                            * (Holes("Bravery_SwordsOwned", 0, 0) - 1) + 103 * i
                            - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2
                        ), 225
                    )
                    graphics.setFont(getFont(675))
                    if this._GenINFO[89] > 0
                        and this._GenINFO[77] > 0
                        and this._GenINFO[88] == i
                        and this._GenINFO[86][i] > 2:
                        graphics.alpha = min(
                            90 + 10
                            * Trigg("sin", -0.05 * i, 1.1),
                            round(100 * this._UIinventory15[50][22].get_alpha())
                        ) / 100
                        graphics.drawString(
                            "T",
                            round(
                                480 - 51.5
                                * (Holes("Bravery_SwordsOwned", 0, 0) - 1) + 103 * i
                                - graphics.font.getTextWidth("T") / Engine.SCALE / 2
                            ), 185
                        )
            if this._UIinventory15On[50][55] == 1 and this._GenINFO[79] > 1.899:
                graphics.alpha = round(100 * this._UIinventory15[50][1].get_alpha())
                  / 100
                graphics.setFont(getFont(223))
                if Holes("StudyBolaiaBonuses", 3, 99) == 1
                    and Holes("Bravery_MinDMG", 0, 0) >= Holes("Bravery_MonsterHP", 0, 0):
                    this._DT1 = "...and_despite_the_odds_guaranteeing_a_1_hit_kill,_I_fought_back_bravely!"
                else:
                    this._DT1 = "...and_despite_the_odds_being_stacked_against_me,_I_didn't_back_down!"
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 68
                )
                graphics.alpha = round(this._UIinventory15[50][2].get_alpha() * 100)
                  / 100
                graphics.setFont(getFont(109))
                this._DT1 = "I_had_to_choose_my_reward_quickly,_the_next_enemy_was_approaching_fast..."
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 95
                )
                graphics.alpha = round(this._UIinventory15[50][3].get_alpha()
                  / 1.5 * 100) / 100
                this._DT1 = "Select_one_of_the_bonuses_below"
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 126
                )
            for i in range(3):
                this._DRI = i
                if this._UIinventory15On[50][round(55 + i)] == 1:
                    graphics.alpha = round(100
                      * this._UIinventory15[50][round(55 + i)].get_alpha())
                      / 100
                    this._DN1 = this._GenINFO[91][round(i + 3)]
                    this._DN2 = this._GenINFO[91][i]
                    this._DT1 = if this._DN2 == 10 then if this._DN1 < 2 then "+1_Opal" else "+"
                      + this._DN1 + "_Opals" else "+"
                      + round(this._DN1) + "@Lv"
                      + StringTools.replace(StringTools.replace(str(CustomLists.HolesInfo[32][floor(this._DN2)]), "+{%", ""), "}x", "")
                    graphics.setFont(getFont(223))
                    if this._GenINFO[91][round(i + 6)] == 1:
                        graphics.setFont(getFont(475))
                        this._DT1 = StringTools.replace(this._DT1, "+", "{")
                    this._DL2 = this._DT1.split("|")
                    for index7 in range(len(this._DL2)):
                        if "temp" == str(this._DL2[index7]).charAt(round(len(str(this._DL2[index7])) - 1)):
                            this._DL2[index7] = str(this._DL2[index7]).substring(0, len(str(this._DL2[index7])))
                        graphics.drawString(
                            str(this._DL2[index7]),
                            round(377 + 103 * this._DRI
                              - graphics.font.getTextWidth(str(this._DL2[index7]))
                              / Engine.SCALE / 2), round(15
                              * index7 - 8.5 * (len(this._DL2) - 1)
                              + 226)
                        )
            graphics.alpha = 1
```

**Uses:** `CommaNotation`, `FontyType`, `Holes`, `NotateNumber`, `RunCodeOfType`, `RunCodeOfTypeXforThingY`, `TimerDisplay`, `Trigg`, `charAt`, `drawString`, `getTextWidth`, `getY`, `get_alpha`, `indexOf`, `linesofText`, `push`, `setFont`, `split`, `substring`  
**Reads:** `CurrentMap`, `CustomLists`, `GetPlayersUsernames`, `Holes`, `Jars`, `MenuType2`, `Number2Letter`, `OtherPlayers`, `TimeAway`, `UserInfo`  

### _event_11

**Inputs:** `graphics`, `t`, `i`

**Tables:** `HoleFountUPG[*][*][0]`, `HoleFountUPG[*][*][3]`, `HoleFountUPG[*][*][7]`, `HolesInfo[29][0]`, `HolesInfo[32][*]`, `HolesInfo[75][*]`, `RandoListo2[10][*]`, `RandoListo2[11][*]`, `RandoListo2[12][*]`

```python
OptionsListAccount_entry = save.OptionsListAccount[round(630
  + (this._DRI + 12 * this._GenINFO[270]))]
RandoListo2_entry = str(CustomLists.RandoListo2[10][floor((this._DRI
  + 12 * this._GenINFO[270]) / 2)])
if this.wrapper.enabled and save.CurrentMap == 216:
    t = save.OtherPlayers
    i = str(save.UserInfo[0])
    if t[i].getY() > 500
        and save.MenuType2 == 69
        and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17:
        graphics.setFont(getFont(108))
        graphics.drawString("THE_COVE", 28, 24)
        graphics.setFont(getFont(734))
        graphics.drawString("競", 133, 20)
        this._DN1 = TotalStats("Drop_Rarity")
        if this._DN1 < 1000000:
            graphics.setFont(getFont(33))
            this._DT1 = if this._DN1 < 100
                then str(NotateNumber(this._DN1, "MultiplierInfo"))
                else CommaNotation(this._DN1) + "#"
        elif this._DN1 < 1000000000000:
            graphics.setFont(getFont(251))
            this._DT1 = if this._DN1 < 100000000 then StringTools.replace(str(NotateNumber(this._DN1
              / 1000000, "MultiplierInfo")), "#", "[{") else CommaNotation(this._DN1
              / 1000000) + "[{"
        else:
            graphics.setFont(getFont(244))
            this._DT1 = if this._DN1 < 100000000000000
                then StringTools.replace(str(NotateNumber(this._DN1
                  / 1000000000000, "MultiplierInfo")), "#", "!千")
                else CommaNotation(this._DN1 / 1000000000000000) + "!千"
        graphics.drawString(this._DT1, 232, 24)
        graphics.setFont(getFont(33))
        if AFKgainrates("Fighting") < 1:
            this._DT1 = floor(1000 * AFKgainrates("Fighting")) / 10 + "%"
        else:
            this._DT1 = CommaNotation(
                100
                * AFKgainrates("Fighting")
            ) + "%"
        graphics.drawString(this._DT1, 427, 24)
        graphics.setFont(getFont(33))
        if WorkbenchStuff("MultiKillTOTAL", 0, 0) < 100:
            this._DT1 = floor(10 * WorkbenchStuff("MultiKillTOTAL", 0, 0)) / 10 + "%"
        else:
            this._DT1 = CommaNotation(WorkbenchStuff("MultiKillTOTAL", 0, 0)) + "%"
        graphics.drawString(this._DT1, 563, 24)
        for i in range(12):
            this._DRI = i
            this._DN1 = save.OptionsListAccount[round(654
              + (floor(this._DRI / 2) + 6 * this._GenINFO[270]))]
            this._DN2 = Holes("Cglunko_upgCost", round(this._DRI
              + 12 * this._GenINFO[270]), 0)
            if this._GenINFO[270] == 0:
                this._Fonto = getFont(475)
                if this._DN1 >= this._DN2:
                    this._DT1 = "蔓"
                else:
                    this._DT1 = "蓬"
                    this._Fonto = getFont(315)
            else:
                this._Fonto = getFont(352)
                if this._DN1 >= this._DN2:
                    this._DT1 = "蔑"
                else:
                    this._DT1 = "蒸"
                    this._Fonto = getFont(315)
            graphics.setFont(getFont(734))
            graphics.drawString(this._DT1, round(round(21
              + 152 * floor(i / 2))), round(41
              + 84 * round(i - 2 * floor(i / 2))))
            if save.OptionsListAccount[round(654 + (floor(this._DRI / 2) + 6 * this._GenINFO[270]))] <= 0:
                graphics.setFont(getFont(472))
                graphics.drawString("輩", round(33
                  + 152 * floor(i / 2)), round(54
                  + 84 * round(i - 2 * floor(i / 2))))
                graphics.setFont(getFont(109))
                this._DT1 = "Until_you_find_a"
                graphics.drawString(
                    this._DT1,
                    round(110 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 152
                      * floor(i / 2)), round(79
                      + 84 * round(i - 2 * floor(i / 2)))
                )
                this._DT1 = ["Gooey", "Quartz"][floor(this._GenINFO[270])]
                  + "temp" + "Triangle Square Pentagon Hexagon Heptagon Nonagon Prismagon Cubigon Pointagon Octagogon Noragon Brillagon".split(" ")[floor(this._DRI
                  / 2 + 6 * this._GenINFO[270])]
                graphics.drawString(
                    this._DT1,
                    round(110 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 152
                      * floor(i / 2)), round(95
                      + 84 * round(i - 2 * floor(i / 2)))
                )
            else:
                if IsXYmouseWithinBounds(round(round(21 + 152 * floor(i / 2))), round(round(169 + 152 * floor(i / 2))), round(41 + 84 * round(i - 2 * floor(i / 2))), round(122 + 84 * round(i - 2 * floor(i / 2)))) == 1
                    and this._DN1 >= this._DN2:
                    graphics.drawString("苦", round(round(21
                      + 152 * floor(i / 2))), round(41
                      + 84 * round(i - 2 * floor(i / 2))))
                graphics.setFont(this._Fonto)
                this._DT1 = if this._DN2 < 10000000
                    then "Cost:" + CommaNotation(this._DN2)
                    else "Cost:" + NotateNumber(this._DN2, "Big")
                graphics.drawString(
                    this._DT1,
                    round(94 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + getFont(734).getTextWidth(RandoListo2_entry)
                      / Engine.SCALE) / 2 + 152
                      * floor(i / 2)), round(63
                      + 84 * round(i - 2 * floor(i / 2)))
                )
                graphics.setFont(getFont(734))
                graphics.drawString(
                    RandoListo2_entry,
                    round(97 - (this._Fonto.getTextWidth(this._DT1)
                      / Engine.SCALE + getFont(734).getTextWidth(RandoListo2_entry)
                      / Engine.SCALE) / 2 + this._Fonto.getTextWidth(this._DT1)
                      / Engine.SCALE + 152 * floor(i
                      / 2)), round(63 + 84 * round(i
                      - 2 * floor(i / 2)) - "011122222223".split("")[floor((this._DRI
                      + 12 * this._GenINFO[270])
                      / 2)])
                )
                graphics.setFont(getFont(472))
                this._DT1 = str(CustomLists.RandoListo2[11][round(this._DRI
                  + 12 * this._GenINFO[270])])
                graphics.drawString(
                    this._DT1,
                    round(75 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 152
                      * floor(i / 2)), round(46
                      + 84 * round(i - 2 * floor(i / 2)))
                )
                if OptionsListAccount_entry >= 100:
                    this._DT1 = "村" + OptionsListAccount_entry
                else:
                    this._DT1 = "既" + OptionsListAccount_entry
                graphics.drawString(
                    this._DT1,
                    round(164 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 152 * floor(i / 2)), round(46
                      + 84 * round(i - 2 * floor(i / 2)))
                )
                this._DT1 = str(CustomLists.RandoListo2[12][round(this._DRI
                  + 12 * this._GenINFO[270])])
                this._DT1 = StringTools.replace(
                    this._DT1, "{",
                    str(CommaNotation(Holes2("Cglunko_upgBon", this._DRI
                      + 12 * this._GenINFO[270], 0)))
                )
                this._DT1 = StringTools.replace(
                    this._DT1, "}",
                    StringTools.replace(
                        str(NotateNumber(1 + Holes2("Cglunko_upgBon", this._DRI
                          + 12 * this._GenINFO[270], 0)
                          / 100, "MultiplierInfo")), "#", ""
                    )
                )
                this._DT1 = StringTools.replace(this._DT1, "$", str(floor(10000
                  * (1 - 1 / (1 + Holes2("Cglunko_upgBon", this._DRI + 12 * this._GenINFO[270], 0) / 100)))
                  / 100))
                this._DL1 = []
                this._DL1.push(136)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                graphics.setFont(this._Fonto)
                for index in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index]),
                        round(99 + 152 * floor(this._DRI
                          / 2) - round(graphics.font.getTextWidth(str(this._DL2[index]))
                          / Engine.SCALE / 2)), round(79
                          + 84 * round(this._DRI
                          - 2 * floor(this._DRI / 2))
                          + 15 * index)
                    )
        graphics.setFont(getFont(734))
        this._DT1 = str(["栄", "柵"][floor(this._GenINFO[270])])
        graphics.drawString(
            this._DT1,
            round(916 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 19
        )
        this._DT1 = "肉"
        if IsXYmouseWithinBounds(916, 941, 17, 42) == 1:
            this._DT1 = "第"
        graphics.drawString(this._DT1, 918, 19)
        if IsXYmouseWithinBounds(746, 912, 17, 42) == 1:
            graphics.drawString("杖", 747, 21)
        this._UIinventory15[43][0].set_alpha(0)
        this._UIinventory15[43][1].set_alpha(0)
        this._UIinventory15[43][2].set_alpha(0)
        this._UIinventory15[43][3].set_alpha(0)
        this._UIinventory15[43][4].set_alpha(0)
        this._UIinventory15[43][5].set_alpha(0)
        this._UIinventory15[43][6].set_alpha(0)
        this._UIinventory15[43][7].set_alpha(0)
        this._UIinventory15[43][8].set_alpha(0)
        this._UIinventory15[43][9].set_alpha(0)
        this._UIinventory15[43][10].set_alpha(0)
        this._UIinventory15[43][11].set_alpha(0)
        for i in range(6):
            this._DN3 = save.OptionsListAccount[round(654
              + (floor(i) + 6 * this._GenINFO[270]))]
            if this._DN3 > 0.01:
                this._UIinventory15[43][floor(i + 6 * this._GenINFO[270])].set_alpha(1)
                this._Fonto = if this._GenINFO[270] == 0
                    then getFont(753)
                    else getFont(779)
                graphics.setFont(getFont(734))
                if round(i + 1) == save.OptionsListAccount[666]
                    and this._GenINFO[270] == 0
                    or round(i + 1) == save.OptionsListAccount[667]
                    and this._GenINFO[270] == 1:
                    this._DT1 = "他"
                    graphics.drawString(this._DT1, round(67 + 152 * i), 213)
                    graphics.drawString("等", round(56 + 152 * i), 209)
                else:
                    this._DT1 = "竹"
                    graphics.drawString(
                        this._DT1,
                        round(111 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 152
                          * i), 215
                    )
                graphics.setFont(this._Fonto)
                this._DT1 = if this._DN3 > 9999999
                    then str(NotateNumber(this._DN3, "Big"))
                    else str(CommaNotation(this._DN3))
                graphics.drawString(
                    this._DT1,
                    round(111 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 152
                      * i), 226
                )
        for i in range(6):
            if save.OptionsListAccount[666] == 0
                and save.OptionsListAccount[639] >= 1
                and this._GenINFO[270] == 0
                or save.OptionsListAccount[667] == 0
                and save.OptionsListAccount[646] >= 1
                and this._GenINFO[270] == 1:
                graphics.setFont(getFont(496))
                this._DT1 = "o"
                graphics.drawString(
                    this._DT1, round(77 + 152 * i),
                    round(245 + 8 * Trigg("sin", -0.1 * i, 2))
                )
    t = save.OtherPlayers
    i = str(save.UserInfo[0])
    if t[i].getY() > 500
        and save.MenuType2 == 69
        and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 15:
        graphics.setFont(getFont(108))
        graphics.drawString("THE_FOUNTAIN", 10, 15)
        graphics.setFont(getFont(652))
        this._DT1 = "言" + save.Holes[7][15] + "本"
        graphics.drawString(
            this._DT1,
            round(103 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 99
        )
        if Holes2("Fountain_BonTOT", 2, 12) >= 1:
            graphics.setFont(getFont(652))
            this._DT1 = str(round(save.OptionsListAccount[601]))
            graphics.drawString(
                this._DT1,
                round(439 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 227
            )
            graphics.drawString("美", 426, 246)
        for i in range(10):
            this._DRI = i
            if save.Holes[30][i] > 0:
                graphics.setFont(getFont(675))
                this._DT1 = ""
                for index2 in range(floor(save.Holes[30][floor(this._DRI)])):
                    this._DT1 += str(CustomLists.HolesInfo[75][floor(this._DRI)])
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 55:
                    getFont(675).set_letterSpacing(-1)
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 55:
                    getFont(675).set_letterSpacing(-2)
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 55:
                    getFont(675).set_letterSpacing(-3)
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 55:
                    getFont(675).set_letterSpacing(-4)
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 55:
                    getFont(675).set_letterSpacing(-5)
                graphics.drawString(
                    this._DT1,
                    round(243 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 55
                      * i), 1
                )
                getFont(675).set_letterSpacing(0)
        if isMouseDown():
            runLater(150, this.actor) given e:
                if isMouseDown():
                    runLater(150, this.actor):
                        if isMouseDown():
                            this._GenINFO[269] = 1
        for i in range(10): # walks save.Number2Letter[0..9]
            if save.Holes[9][round(30 + i)] > 0:
                if str(save.Number2Letter[i]) in str(save.Holes[11][83]):
                    graphics.alpha = 0.5
                graphics.setFont(getFont(675))
                this._DT1 = str(CustomLists.HolesInfo[29][0]).charAt(round(30 + i))
                graphics.drawString(
                    this._DT1,
                    round(242 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 55
                      * i), 4 + 3
                    * Trigg("sin", -0.14 * i, 1.3)
                )
                graphics.setFont(getFont(109))
                if save.Holes[11][82] == i:
                    graphics.setFont(getFont(223))
                this._DT1 = str(NotateNumber(save.Holes[9][round(30 + i)], "Big"))
                graphics.drawString(
                    this._DT1,
                    round(242 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 55
                      * i), 35
                )
                graphics.alpha = 1
        graphics.setFont(getFont(675))
        this._Fonto = getFont(137)
        if Holes("CanWeAfford_Fountain", 0, 0) == 0:
            this._Fonto = getFont(315)
            graphics.drawString("G", 97, 68)
        graphics.setFont(this._Fonto)
        this._DT1 = str(NotateNumber(Holes("Fountain_OpalCost", 0, 0), "TinyE"))
        graphics.drawString(
            this._DT1,
            round(58 - (this._Fonto.getTextWidth(this._DT1) / Engine.SCALE + 26)
              / 2), 74
        )
        graphics.setFont(getFont(675))
        graphics.drawString(
            str(CustomLists.HolesInfo[29][0]).charAt(round(30
              + min(9, floor(save.Holes[7][15] / 5)))),
            round(58 - (this._Fonto.getTextWidth(this._DT1) / Engine.SCALE * -1 + 26)
              / 2), 65
        )
        graphics.setFont(getFont(675))
        this._DN1 = 0
        for i in range(floor(Holes2("SpacesOwned", 0, 0))):
            if len(save.Holes[29][i]) >= 1:
                this._DN1 = 1
                break
        if this._DN1 == 0
            or IsXYmouseWithinBounds(120, 212, 0, 34) == 1
            and isMouseDown():
            this._DT1 = "识"
        else:
            this._DT1 = "诉"
        graphics.drawString(this._DT1, 128, 12)
        if Holes2("Fountain_BonTOT", 0, 0) == 0:
            graphics.drawString("钞", 132, 35)
        else:
            if save.Holes[11][80] == Holes2("Fountain_WatersOwned", 0, 0):
                this._DN1 = 0
            else:
                this._DN1 = round(save.Holes[11][80] + 1)
            if IsXYmouseWithinBounds(127, 212, 56, 99) == 1 and isMouseDown():
                graphics.drawString(str(["念", "志", "心"][floor(this._DN1)]), 138, 63)
            else:
                graphics.drawString(str(["怒", "忘", "必"][floor(this._DN1)]), 138, 63)
        this._DN1 = this._UIinventory15[42][2].get_x() / Engine.SCALE
        graphics.setFont(getFont(472))
        this._DT1 = if this._GenINFO[267] == -1 then "Select_an_upgrade!"
            else str(CustomLists.HoleFountUPG[floor(save.Holes[11][80])][floor(this._GenINFO[267])][0])
        graphics.drawString(
            this._DT1,
            round(101 - graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE / 2 + this._DN1), 14
        )
        if this._GenINFO[267] != -1:
            this._DN2 = save.Holes[31][floor(save.Holes[11][80])][floor(this._GenINFO[267])]
            if this._DN2 >= 1000:
                graphics.setFont(getFont(564))
            elif this._DN2 >= 250:
                graphics.setFont(getFont(324))
            elif this._DN2 >= 100:
                graphics.setFont(getFont(323))
            elif this._DN2 >= 50:
                graphics.setFont(getFont(322))
            else:
                graphics.setFont(getFont(319))
            this._DT1 = "钥_" + CommaNotation(this._DN2)
            graphics.drawString(
                this._DT1,
                round(104 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 + this._DN1), 34
            )
        if this._GenINFO[267] == -1:
            this._DT1 = "Leveling_up_an_upgrade_to_Lv.10_unlocks_new_upgrades_to_choose_from!"
        else:
            this._DT1 = str(CustomLists.HoleFountUPG[floor(save.Holes[11][80])][floor(this._GenINFO[267])][7])
            this._DT1 = StringTools.replace(
                this._DT1, "{",
                str(CommaNotation(Holes2("Fountain_BonTOT", save.Holes[11][80], this._GenINFO[267])))
            )
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                StringTools.replace(
                    str(NotateNumber(1 + Holes2("Fountain_BonTOT", save.Holes[11][80], this._GenINFO[267])
                      / 100, "MultiplierInfo")), "#", ""
                )
            )
            if save.Holes[11][80] == 0:
                if not (this._GenINFO[267] != 2
                    and this._GenINFO[267] != 3
                    and this._GenINFO[267] != 4):
                    this._DN2 = Holes2("Fount_CurrencyBaseValue", round(this._GenINFO[267]
                      - 2), 0)
                    this._DT1 = if this._DN2 < 1000000
                        then StringTools.replace(this._DT1, "$", str(CommaNotation(this._DN2)))
                        else StringTools.replace(this._DT1, "$", str(NotateNumber(this._DN2, "Big")))
                if this._GenINFO[267] == 2:
                    if Holes2("Fount_CurrencyALLmulti", 0, 0) > 1000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "^",
                            NotateNumber(
                                Holes2("Fount_CurrencyALLmulti", 0, 0), "Big"
                            ) + "x"
                        )
                    else:
                        this._DT1 = StringTools.replace(this._DT1, "^", round(100
                          * Holes2("Fount_CurrencyALLmulti", 0, 0))
                          / 100 + "x")
                if this._GenINFO[267] == 8:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(10000
                      * Holes2("Fount_CurrencyKEEP", 0, 0))
                      / 100))
                if this._GenINFO[267] == 9:
                    this._DT1 = StringTools.replace(
                        this._DT1, "#",
                        str(TimerDisplay(max(0, Holes2("FountainBar_REQ", 0, 0))
                          / Holes2("FountainBar_Speed", 0, 0)))
                    )
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(TimerDisplay(max(0, Holes2("FountainBar_REQ", 0, 0)
                          - save.Holes[33][0]) / (Holes2("FountainBar_Speed", 0, 0)
                          * max(1, Holes2("FountainBar_ActiveSpdMulti", 0, 0)))))
                    )
                if this._GenINFO[267] == 10:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(Holes2("SpacesOwned", 0, 0))))
                if this._GenINFO[267] == 11:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(Holes2("MaxStackSize", 0, 0))))
                if not (this._GenINFO[267] != 10 and this._GenINFO[267] != 11):
                    this._DT1 = StringTools.replace(this._DT1, "#", str(round(Holes2("MaxCoinz", 0, 0))))
                if this._GenINFO[267] == 12:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * Holes2("FountainBar_ActiveSpdMulti", 0, 0))
                      / 100))
                    if Holes2("FountainBar_ActiveSpdMulti", 0, 0) > 1:
                        this._DT1 += "temp@_While_you're_active_here,temp@_the_fountain_fills_every_@temp"
                          + TimerDisplay(
                            Holes2("FountainBar_REQ", 0, 0)
                            / (
                                Holes2("FountainBar_Speed", 0, 0)
                                * max(1, Holes2("FountainBar_ActiveSpdMulti", 0, 0))
                            )
                        )
                if this._GenINFO[267] == 19:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(
                            round(
                                100
                                * (
                                    1
                                    + getLOG(save.Holes[9][3])
                                    * Holes2("Fountain_BonTOT", 0, 19) / 100
                                )
                            ) / 100
                        )
                    )
            elif save.Holes[11][80] == 1:
                if not (this._GenINFO[267] != 2
                    and this._GenINFO[267] != 3
                    and this._GenINFO[267] != 4):
                    this._DN2 = Holes2("Fount_CurrencyBaseValue", round(this._GenINFO[267]
                      + 1), 0)
                    this._DT1 = if this._DN2 < 1000000
                        then StringTools.replace(this._DT1, "$", str(CommaNotation(this._DN2)))
                        else StringTools.replace(this._DT1, "$", str(NotateNumber(this._DN2, "Big")))
                if this._GenINFO[267] == 8:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(1 / Holes2("Fount_RoyalChance", 0, 0)))
                    )
                if this._GenINFO[267] == 9:
                    this._DT1 = StringTools.replace(this._DT1, "$", str(round(100
                      * Holes2("Fount_RoyalMulti", 0, 0))
                      / 100))
                if this._GenINFO[267] == 10:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(Holes2("Fount_MarblePerFill", 0, 0)))
                    )
                if this._GenINFO[267] == 19:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(
                            round(
                                100
                                * (
                                    1
                                    + getLOG(save.Holes[9][16])
                                    * Holes2("Fountain_BonTOT", 1, 19) / 100
                                )
                            ) / 100
                        )
                    )
            elif save.Holes[11][80] == 2:
                if this._GenINFO[267] == 2
                    or this._GenINFO[267] == 3
                    or this._GenINFO[267] == 4:
                    this._DN2 = Holes2("Fount_CurrencyBaseValue", round(this._GenINFO[267]
                      + 4), 0)
                    this._DT1 = if this._DN2 < 1000000
                        then StringTools.replace(this._DT1, "$", str(CommaNotation(this._DN2)))
                        else StringTools.replace(this._DT1, "$", str(NotateNumber(this._DN2, "Big")))
                    this._DT1 = StringTools.replace(
                        this._DT1, "^",
                        NotateNumber(
                            pow(Holes2("Fount_CurrencyALLmulti", 0, 0), 0.5), "Big"
                        ) + "x"
                    )
                elif this._GenINFO[267] == 8:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(1 / (max(0.001, Holes2("Fount_LuckyCoinChance", 0, 0))
                          / pow(0.25, save.Holes[30][0]))))
                    )
                elif this._GenINFO[267] == 9:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(Holes2("Fount_LuckyCoinValuePER", 0, 0)))
                    )
                elif this._GenINFO[267] == 11:
                    if Holes2("Fount_DuckMulti", 0, 0) < 1000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            StringTools.replace(
                                str(NotateNumber(Holes2("Fount_DuckMulti", 0, 0), "MultiplierInfo")), "#", ""
                            )
                        )
                    else:
                        this._DT1 = StringTools.replace(
                            this._DT1, "$",
                            str(CommaNotation(Holes2("Fount_DuckMulti", 0, 0)))
                        )
                elif this._GenINFO[267] == 12:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$",
                        str(CommaNotation(1 / Holes2("Fount_DuckChance", 0, 0)))
                    )
        this._DL1 = []
        this._DL1.push(170)
        this._DL1.push(0)
        this._DL1.push("")
        this._Fonto = getFont(109)
        this._DL1.push(this._Fonto)
        this._DL2 = linesofText(this._DT1, this._DL1)
        graphics.setFont(this._Fonto)
        for i in range(len(this._DL2)):
            graphics.drawString(
                str(this._DL2[i]),
                round(this._DN1 + 104 - round(graphics.font.getTextWidth(str(this._DL2[i]))
                  / Engine.SCALE / 2)), round(55
                  + 18 * i)
            )
        if this._GenINFO[267] != -1:
            graphics.setFont(getFont(675))
            this._Fonto = getFont(137)
            if Holes("CanWeAfford_FountainUPG", save.Holes[11][80], this._GenINFO[267]) == 0:
                this._Fonto = getFont(315)
            if IsXYmouseWithinBounds(868, 960, 214, 260) == 1
                and isMouseDown()
                or Holes("CanWeAfford_FountainUPG", save.Holes[11][80], this._GenINFO[267]) == 0:
                this._DT1 = str(["演", "漏", "漁"][floor(save.Holes[11][80])])
            else:
                this._DT1 = str(["潤", "潜", "漬"][floor(save.Holes[11][80])])
            graphics.drawString(this._DT1, round(99 + this._DN1), 214)
            graphics.setFont(this._Fonto)
            this._DT1 = str(NotateNumber(Holes("Cost_FountainUPG", save.Holes[11][80], this._GenINFO[267]), "TinyE"))
            graphics.drawString(
                this._DT1,
                round(57 - (this._Fonto.getTextWidth(this._DT1) / Engine.SCALE + 26)
                  / 2 + this._DN1), 240
            )
            graphics.setFont(getFont(675))
            graphics.drawString(
                str(CustomLists.HolesInfo[29][0]).charAt(round(30
                  + CustomLists.HoleFountUPG[floor(save.Holes[11][80])][floor(this._GenINFO[267])][3])),
                round(57 - (this._Fonto.getTextWidth(this._DT1)
                  / Engine.SCALE * -1 + 26)
                  / 2 + this._DN1), 231
            )
            graphics.setFont(getFont(109))
            this._DT1 = "貴COST貯"
            graphics.drawString(
                this._DT1,
                round(55 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2 + this._DN1), 221
            )
        if Holes2("Fountain_BonTOT", 1, 10) >= 1
            and Holes("CanWeBUY_Marbleize", save.Holes[11][80], this._GenINFO[267]) == 1:
            graphics.setFont(getFont(675))
            this._DN1 = 763
            this._DN2 = 270
            graphics.drawString("钥", round(this._DN1), round(this._DN2))
            if this._GenINFO[267] == -1:
                graphics.setFont(getFont(109))
                this._DT1 = "Your_marble:"
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 103 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 34)
                )
                graphics.setFont(getFont(336))
                if save.Holes[11][81] > 9999999:
                    this._DT1 = "感" + NotateNumber(
                        save.Holes[11][81], "Big"
                    )
                else:
                    this._DT1 = "感" + CommaNotation(save.Holes[11][81])
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 103 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 52)
                )
            else:
                graphics.setFont(getFont(109))
                this._DT1 = "Multiply_Bonus_by_" + Holes2(
                    "Fountain_MarbleBonNEXT",
                    save.Holes[11][80], this._GenINFO[267]
                ) + "x"
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 103 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 14)
                )
                graphics.setFont(getFont(336))
                if save.Holes[11][81] > 9999999:
                    this._DT1 = "感" + NotateNumber(
                        save.Holes[11][81], "Big"
                    )
                else:
                    this._DT1 = "感" + CommaNotation(save.Holes[11][81])
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 103 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 32)
                )
                graphics.setFont(getFont(109))
                this._DT1 = "貴COST貯"
                graphics.drawString(
                    this._DT1,
                    round(56 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + this._DN1), round(this._DN2
                      + 64)
                )
                graphics.setFont(getFont(675))
                this._Fonto = getFont(137)
                if Holes("CanWeAfford_Marbleize", save.Holes[11][80], this._GenINFO[267]) == 0:
                    this._Fonto = getFont(315)
                if IsXYmouseWithinBounds(104 + this._DN1, 194 + this._DN1, 56 + this._DN2, 97 + this._DN2) == 1
                    and isMouseDown()
                    or Holes("CanWeAfford_Marbleize", save.Holes[11][80], this._GenINFO[267]) == 0:
                    this._DT1 = "钦"
                else:
                    this._DT1 = "钩"
                graphics.drawString(this._DT1, round(106
                  + this._DN1), round(57 + this._DN2))
                graphics.setFont(this._Fonto)
                this._DT1 = str(NotateNumber(Holes("Fount_MarbleizeCost", save.Holes[11][80], this._GenINFO[267]), "TinyE"))
                graphics.drawString(
                    this._DT1,
                    round(57 - (this._Fonto.getTextWidth(this._DT1) / Engine.SCALE + 26)
                      / 2 + this._DN1), round(83
                      + this._DN2)
                )
                graphics.setFont(getFont(675))
                graphics.drawString(
                    "担",
                    round(57 - (this._Fonto.getTextWidth(this._DT1)
                      / Engine.SCALE * -1 + 26)
                      / 2 + this._DN1), round(79
                      + this._DN2)
                )
        for i in range(3):
            if Holes2("FountainBar_DoWeHave", i, 0) == 1:
                this._UIinventory15[42][round(6 + i)].set_alpha(1)
                this._UIinventory15[42][round(9 + i)].set_alpha(1)
                AdjustImgInst(
                    "height", this._UIinventory15[42][round(9 + i)], 100
                    * ceil(
                        93
                        * (
                            1
                            - min(
                                1,
                                save.Holes[33][i]
                                / Holes2("FountainBar_REQ", i, 0)
                            )
                        )
                    )
                )
                graphics.setFont(getFont(80))
                getFont(80).set_letterSpacing(-1)
                this._DN1 = save.Holes[33][i]
                    / Holes2("FountainBar_REQ", i, 0) * 100
                this._DT1 = if this._DN1 < 1 then round(100 * this._DN1)
                  / 100 + "%" else if this._DN1 < 10 then round(10 * this._DN1)
                  / 10 + "%" else round(this._DN1)
                  + "%"
                graphics.drawString(
                    this._DT1,
                    round(
                        566
                        - getFont(80).getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + 32
                          * i
                    ), 203
                )
                getFont(80).set_letterSpacing(0)
        for i in range(20):
            if Holes2("Fountain_UpgUnlocked", save.Holes[11][80], i) == 1
                and this._UIinventory15On[43][i] == 1:
                this._UIinventory15[43][round(2 * i)].set_alpha(1)
                this._UIinventory15[43][round(2 * i + 1)].set_alpha(1)
        if save.Holes[11][80] == 1:
            this._UIinventory15[42][3].set_alpha(1)
        else:
            this._UIinventory15[42][3].set_alpha(0)
        if save.Holes[11][80] == 2:
            this._UIinventory15[42][4].set_alpha(1)
        else:
            this._UIinventory15[42][4].set_alpha(0)
    if this._GenINFO[55] == 1
        and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 12:
        graphics.alpha = 100 * this._UIinventory15[67][90].get_alpha() / 100
        graphics.setFont(getFont(675))
        graphics.drawString("拼", 14, 14)
        graphics.setFont(getFont(109))
        graphics.drawString("Memory_Match_Round_议"
          + round(this._GenINFO[196] + 1), 37, 20)
        if this._GenINFO[210] == 0:
            save.Holes[11][75] = max(round(this._GenINFO[196] + 1), save.Holes[11][75])
        graphics.drawString(round(max(0, this._GenINFO[194]))
          + "_Attempts_Left", 37, 42)
        graphics.alpha = 1
        if this._GenINFO[204] == 0
            and this._GenINFO[193] < 2
            and this._GenINFO[196] < 1:
            if this._GenINFO[210] == 1:
                graphics.setFont(getFont(137))
                this._DT1 = "Welcome_to_Pure_Memory_Mode_sir._No_time_limit,_just_mind_limit."
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 50
                )
                this._DT1 = "The_best_round_you've_ever_reached_is:temp"
                  + round(save.OptionsListAccount[353] + 1)
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 77
                )
            else:
                graphics.setFont(getFont(137))
                this._DT1 = "Try_to_match_all_of_the_cards._Failing_will_cost_you_1_attempt."
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 50
                )
                this._DT1 = "You_must_make_an_attempt_before_time_runs_out!"
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 77
                )
                this._DT1 = "Time_starts_once_you_make_your_1st_attempt."
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 97
                )
        graphics.setFont(getFont(707))
        if Holes("W_instamatches", 0, 0) >= 1 and this._GenINFO[193] < 3:
            if this._GenINFO[200] <= 0:
                graphics.alpha = 0.4
            graphics.drawString("P", 816, 13)
            graphics.setFont(getFont(475))
            graphics.drawString(round(max(0, this._GenINFO[200])) + "_Left", 836, 39)
        graphics.alpha = 1
        if this._UIinventory15On[67][89] == 1 and this._GenINFO[193] > 2.499:
            graphics.alpha = round(100 * this._UIinventory15[67][100].get_alpha()) / 100
            graphics.setFont(getFont(223))
            this._DT1 = "...and_with_that_final_mistake,_my_run_to_be_World_Champion_was_over."
            graphics.drawString(
                this._DT1,
                round(480 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 68
            )
            graphics.alpha = round(this._UIinventory15[67][101].get_alpha() * 100) / 100
            graphics.setFont(getFont(109))
            this._DT1 = "But_the_prizepool_paid_out_more_than_just_1st_Place!"
            graphics.drawString(
                this._DT1,
                round(480 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 95
            )
            graphics.alpha = round(this._UIinventory15[67][102].get_alpha() / 1.5 * 100)
              / 100
            this._DT1 = "Select_one_of_the_bonuses_below"
            graphics.drawString(
                this._DT1,
                round(480 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 126
            )
        if this._GenINFO[193] >= 3:
            graphics.alpha = round(100 * this._UIinventory15[67][89].get_alpha()) / 100
            graphics.setFont(getFont(324))
            graphics.drawString("酒", 236, 26)
            graphics.drawString(str(round(this._GenINFO[209])), 262, 30)
            graphics.setFont(getFont(675))
            graphics.drawString("S", 743, 21)
            graphics.setFont(getFont(109))
            this._DN4 = 0
            for i in range(11):
                graphics.alpha = min(
                    round(100 * this._UIinventory15[67][89].get_alpha()), 90 + 10
                    * Trigg("sin", -0.05 * i, 1.1)
                ) / 100
                if this._DN4 < 12:
                    if i == 0:
                        this._DN1 = this._GenINFO[208][10]
                        this._DT1 = if this._DN1 == 1 then round(this._DN1)
                          + "_Opal" else round(this._DN1)
                          + "_Opals"
                    else:
                        this._DN1 = this._GenINFO[208][i - 1]
                        this._DT1 = "+" + round(this._DN1)
                          + "@Lv" + StringTools.replace(StringTools.replace(StringTools.replace(str(CustomLists.HolesInfo[32][round(i - 1 + 20)]), "|", "temp"), "+{%", ""), "}x", "")
                        if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 190:
                            this._DT1 = this._DT1.substring(0, 27) + "..."
                    if this._DN1 > 0:
                        graphics.drawString(
                            this._DT1,
                            round(838 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(49
                              + 18 * this._DN4)
                        )
                        this._DN4 += 1
            graphics.alpha = 1
            for i in range(3):
                this._DRI = i
                if this._UIinventory15On[67][round(103 + i)] == 1:
                    graphics.alpha = round(100
                      * this._UIinventory15[67][round(103 + i)].get_alpha())
                      / 100
                    this._DN1 = this._GenINFO[207][round(i + 3)]
                    this._DN2 = this._GenINFO[207][i]
                    this._DT1 = if this._DN2 == 10 then if this._DN1 < 2 then "+1_Opal" else "+"
                      + this._DN1 + "_Opals" else "+"
                      + round(this._DN1) + "@Lv"
                      + StringTools.replace(StringTools.replace(str(CustomLists.HolesInfo[32][floor(this._DN2 + 20)]), "+{%", ""), "}x", "")
                    graphics.setFont(getFont(223))
                    if this._GenINFO[207][round(i + 6)] == 1:
                        graphics.setFont(getFont(475))
                        this._DT1 = StringTools.replace(this._DT1, "+", "{")
                    this._DL2 = this._DT1.split("|")
                    for index3 in range(len(this._DL2)):
                        if "index3" == str(this._DL2[index3]).charAt(round(len(str(this._DL2[index3])) - 1)):
                            this._DL2[index3] = str(this._DL2[index3]).substring(0, len(str(this._DL2[index3])))
                        graphics.drawString(
                            str(this._DL2[index3]),
                            round(377 + 103 * this._DRI
                              - graphics.font.getTextWidth(str(this._DL2[index3]))
                              / Engine.SCALE / 2), round(15
                              * index3 - 8.5 * (len(this._DL2) - 1)
                              + 226)
                        )
            graphics.alpha = 1
```

**Uses:** `AFKgainrates`, `AdjustImgInst`, `CommaNotation`, `Holes`, `Holes2`, `IsXYmouseWithinBounds`, `NotateNumber`, `TimerDisplay`, `TotalStats`, `Trigg`, `WorkbenchStuff`, `charAt`, `drawString`, `getLOG`, `getTextWidth`, `getY`, `get_alpha`, `get_x`, `indexOf`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_letterSpacing`, `split`, `substring`  
**Reads:** `CurrentMap`, `CustomLists`, `GetPlayersUsernames`, `Holes`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `OtherPlayers`, `UserInfo`  

### _event_12

**Inputs:** `e`

**Tables:** `HolesInfo[21][*]`, `HolesInfo[35][*]`, `HolesInfo[48][*]`, `HolesInfo[64][*]`

```python
if this.wrapper.enabled:
    if this._GenINFO[73] > 0:
        if save.Holes[1][0] >= 1:
            for s in range(8):
                if save.Holes[1][s] >= 1:
                    save.Holes[2][s] += Holes("VillagerExpPerHour", s, 0)
                      * (this._GenINFO[73] / 3600)
            if save.Holes[1][4] >= 1:
                save.Holes[27][floor(save.Holes[11][61])] += Holes("BolaiaStudyRate", 0, 0)
                  * (this._GenINFO[73] / 3600)
                if GamingStatType("SuperBitType", 43, 0) == 1:
                    if round(save.Holes[11][61] - 1) >= 0:
                        save.Holes[27][round(save.Holes[11][61]
                          - 1)] += Holes("BolaiaStudyRate", 0, 0)
                          * (this._GenINFO[73] / 3600)
                    if round(save.Holes[11][61] + 1) < Holes("CavernsOwned", 0, 0):
                        save.Holes[27][round(save.Holes[11][61]
                          + 1)] += Holes("BolaiaStudyRate", 0, 0)
                          * (this._GenINFO[73] / 3600)
            for s in range(floor(Holes("BucketsOwned", 0, 0))):
                save.Holes[9][floor(save.Holes[10][s])] += Holes("BucketFillRate", s, 0)
                  * (this._GenINFO[73] / 3600)
            for s in range(10):
                if save.Holes[9][s] >= Holes("SedimentMax", s, 0):
                    save.Holes[9][s] = Holes("SedimentMax", s, 0)
                    if not (save.Holes[11][10] != 1
                        or save.Holes[8][s] >= 14
                        and Holes("B_UPG", 13, 1) == 0):
                        save.Holes[9][s] -= Holes("SedimentMax", s, 0)
                            / round(2 + 2 * Holes("StudyBolaiaBonuses", 0, 99))
                        save.Holes[8][s] += 1
                        if this._UIinventory15On[43][0] == 1
                            and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 0:
                            this._TRIGGEREDtext = "ab"
                            this._customEvent_CavernStuffz()
            for s in range(4):
                if round(Holes("CavernsOwned", 0, 0) + 1) >= ["3", "9", "12", "18"][s]:
                    save.Holes[11][round(11 + s)] += this._GenINFO[73]
            if Holes("CavernsOwned", 0, 0) >= 5:
                for index in range(4):
                    if save.Holes[11][19] == index:
                        save.Holes[18][2 * index] += Holes("BellExpPerHR", index, 0)
                          * (this._GenINFO[73] / 3600)
            if Holes("CavernsOwned", 0, 0) >= 6 and this._GenINFO[113] == 0:
                save.Holes[11][22] += Holes("HarpPOWperHR", 0, 0)
                  * (this._GenINFO[73] / 3600)
                this._GenINFO[112] = save.Holes[11][22]
            if Holes("CavernsOwned", 0, 0) >= 11:
                this._DN4 = 0
                for index2 in range(floor(Holes("JarProductionSlots", 0, 0))):
                    this._DRI = index2
                    save.Holes[25][round(this._DRI
                      + 3)] += Holes("JarProductionPerHR", index2, 0)
                      * (this._GenINFO[73] / 3600)
                    if save.Holes[25][round(this._DRI + 3)] >= Holes("JarProductionREQ", round(save.Holes[25][floor(this._DRI)]), 0):
                        if len(save.Jars) < 120:
                            this._DL1 = []
                            this._DN2 = Holes("JarPosition", 0, 0)
                            this._DN3 = Holes("JarPosition", 1, this._DN2)
                            this._DL1.push(save.Holes[25][floor(this._DRI)])
                            this._DL1.push(floor(getLOG(save.Holes[25][round(this._DRI + 3)]
                              / Holes("JarProductionREQ", round(save.Holes[25][floor(this._DRI)]), 0))))
                            this._DL1.push(this._DN2)
                            this._DL1.push(this._DN3)
                            this._DL1.push(randomFloat())
                            save.Jars.push(this._DL1)
                        else:
                            if randomFloat() < 0.1:
                                for index3 in range(len(save.Jars)):
                                    if save.Holes[25][floor(this._DRI)] == save.Jars[index3][0]
                                        and round(save.Jars[index3][1]) <= floor(getLOG(save.Holes[25][round(this._DRI + 3)] / Holes("JarProductionREQ", round(save.Holes[25][floor(this._DRI)]), 0))):
                                        save.Jars[index3][1] = round(floor(getLOG(save.Holes[25][round(this._DRI + 3)]
                                          / Holes("JarProductionREQ", round(save.Holes[25][floor(this._DRI)]), 0)))
                                          + 1)
                                        save.Jars[index3][4] = randomFloat()
                                        break
                            for u in range(len(save.Jars)):
                                if save.Holes[25][floor(this._DRI)] == save.Jars[u][0]
                                    and round(save.Jars[u][1]) < floor(getLOG(save.Holes[25][round(this._DRI + 3)] / Holes("JarProductionREQ", round(save.Holes[25][floor(this._DRI)]), 0))):
                                    save.Jars[u][1] = floor(getLOG(save.Holes[25][round(this._DRI + 3)]
                                      / Holes("JarProductionREQ", round(save.Holes[25][floor(this._DRI)]), 0)))
                                    save.Jars[u][4] = randomFloat()
                                    break
                        save.Holes[25][round(index2
                          + 3)] -= Holes("JarProductionREQ", round(save.Holes[25][index2]), 0)
                            * pow(
                                10,
                                floor(getLOG(save.Holes[25][round(index2 + 3)]
                                  / Holes("JarProductionREQ", round(save.Holes[25][index2]), 0)))
                            )
                        this._DN4 = 1
                if this._DN4 == 1 and save.CurrentMap == 216:
                    this._TRIGGEREDtext = "i"
                    this._customEvent_CavernStuffz2()
            if Holes("CavernsOwned", 0, 0) >= 16:
                if Holes2("FountainBar_DoWeHave", 0, 0) == 1:
                    save.Holes[33][0] += Holes2("FountainBar_Speed", 0, 0)
                      * this._GenINFO[73]
                if Holes2("FountainBar_DoWeHave", 1, 0) == 1:
                    save.Holes[33][1] += Holes2("FountainBar_Speed", 1, 0)
                      * this._GenINFO[73]
                if Holes2("FountainBar_DoWeHave", 2, 0) == 1:
                    save.Holes[33][2] += Holes2("FountainBar_Speed", 2, 0)
                      * this._GenINFO[73]
                this._DN4 = 0
                if save.Holes[33][0] >= Holes2("FountainBar_REQ", 0, 0):
                    save.Holes[33][0] -= Holes2("FountainBar_REQ", 0, 0)
                    this._DL1 = []
                    for s in range(floor(Holes2("SpacesOwned", 0, 0))):
                        if len(save.Holes[29][s]) < Holes2("MaxStackSize", 0, 0):
                            this._DL1.push(s)
                    if len(this._DL1) == 0:
                        this._DN2 = Holes2("Fount_GenerateCoin", 0, 0)
                        save.Holes[9][round(30
                          + this._DN2)] += Holes2("Fount_CurrencyTotValue", this._DN2, 0)
                            * Holes2("Fount_CurrencyKEEP", 0, 0)
                    else:
                        this._DN1 = this._DL1[randomInt(0, len(this._DL1) - 1)]
                        this._DN2 = Holes2("Fount_GenerateCoin", 0, 0)
                        save.Holes[29][floor(this._DN1)].push(this._DN2)
                        this._DN4 = 1
                    if randomFloat() < Holes2("Fount_RoyalChance", 0, 0)
                        and Holes2("Fountain_BonTOT", 1, 8) > 0:
                        for index4 in range(floor(Holes2("SpacesOwned", 0, 0))):
                            if save.Holes[34][index4] < 1:
                                this._DN4 = 1
                                save.Holes[34][index4] = 1
                                break
                if save.Holes[33][1] >= Holes2("FountainBar_REQ", 1, 0):
                    save.Holes[33][1] -= Holes2("FountainBar_REQ", 1, 0)
                    save.Holes[11][81] += Holes2("Fount_MarblePerFill", 1, 0)
                if save.Holes[33][2] >= Holes2("FountainBar_REQ", 2, 0):
                    save.Holes[33][2] -= Holes2("FountainBar_REQ", 2, 0)
                    if randomFloat() < Holes2("Fount_DuckChance", 0, 0):
                        save.OptionsListAccount[601] = round(save.OptionsListAccount[601]
                          + 1)
                if this._DN4 == 1 and save.CurrentMap == 216:
                    this._TRIGGEREDtext = "d"
                    this._customEvent_CavernStuffz3()
                if save.CurrentMap == 216:
                    this._GenINFO[268] = round(this._GenINFO[268] - 1)
                    if round(this._GenINFO[268]) == 0:
                        for index5 in range(len(this._UIinventory15On[84])):
                            if this._UIinventory15On[84][index5] == 1:
                                removeImage(this._UIinventory15[84][index5])
                                this._UIinventory15On[84][index5] = 0
                        this._UIinventory15[84] = []
                        this._UIinventory15On[84] = []
        this._GenINFO[73] = 0
    if save.CurrentMap == 216:
        if save.MenuType2 == 68:
            this._GenINFO[102] -= 1
            if this._GenINFO[102] < 0:
                for index6 in range(8):
                    if this._GenINFO[42] == index6
                        and save.Holes[2][index6] >= Holes("VillagerExpREQ", index6, 0):
                        save.Holes[2][index6] -= Holes("VillagerExpREQ", index6, 0)
                        save.Holes[1][index6] += 1
                        this._GenINFO[68] = 0
                        this._TRIGGEREDtext = "g"
                        this._customEvent_HoleStuffz()
                        save.PopupType = 175
                        save.DummyNumber = 0
                        createRecycledActor(
                            getActorType(40), 61 + randomInt(-41, 41), 69
                              + randomInt(-15, 15) + 46
                              * index6, 0
                        )
                        this._GenINFO[102] = 15
            this._GenINFO[68] -= 1
            if this._GenINFO[68] <= 0 and this._UIinventory15On[35] == 1:
                GrowImgInstREAL(
                    this._UIinventory15[35], -100
                    * round(
                        563
                        * max(
                            0,
                            min(
                                1,
                                (
                                    Holes("VillagerExpREQ", this._GenINFO[42], 0)
                                    - save.Holes[2][floor(this._GenINFO[42])]
                                )
                                / Holes("VillagerExpREQ", this._GenINFO[42], 0)
                            )
                        )
                    ), 100, 0.5, "Normal Out"
                )
                for index7 in range(8):
                    if this._UIinventory15On[47][index7] == 1:
                        GrowImgInstREAL(
                            this._UIinventory15[47][index7], -100
                            * round(
                                85
                                * max(
                                    0,
                                    min(
                                        1,
                                        (
                                            Holes("VillagerExpREQ", index7, 0)
                                            - save.Holes[2][index7]
                                        )
                                        / Holes("VillagerExpREQ", index7, 0)
                                    )
                                )
                            ), 100, 0.3, "Normal Out"
                        )
                this._GenINFO[68] = 15
        if save.MenuType2 == 68:
            if this._UIinventory15On[49] == 1:
                this._UIinventory15[49].set_alpha(min(100, max(0, 10
                  * (100 * this._UIinventory15[35].get_scaleX() / 100 + 563)))
                  / 100)
                setXForImage(
                    this._UIinventory15[49],
                    round(792 + 100 * this._UIinventory15[35].get_scaleX() / 100)
                )
            if this._GenINFO[42] == 0 and this._UIinventory15On[36][8] == 1:
                this._UIinventory15[36][8].set_rotation(17 * Trigg("sin", 0, 1.05))
            if this._GenINFO[49] == 1:
                this._GenINFO[45] = max(0, min(164, getMouseY() - 165))
                this._GenINFO[46] = min(this._GenINFO[50], this._GenINFO[45]
                  / (164 / (1 + this._GenINFO[50])))
                if floor(this._GenINFO[46]) != floor(this._GenINFO[47]):
                    this._GenINFO[47] = floor(this._GenINFO[46])
                    this._TRIGGEREDtext = "g"
                    this._customEvent_HoleStuffz()
            if this._GenINFO[122] == 1:
                this._GenINFO[119] = max(0, min(252, getMouseY() - 165))
                this._GenINFO[120] = min(this._GenINFO[123], this._GenINFO[119]
                  / (252 / (1 + this._GenINFO[123])))
                if floor(this._GenINFO[120]) != floor(this._GenINFO[121]):
                    this._GenINFO[121] = floor(this._GenINFO[120])
                    for index8 in range(5):
                        this._UIinventory15[36][index8].set_alpha(0)
                        if round(index8 + floor(this._GenINFO[120])) < Holes("MeasurementsOwned", 0, 0):
                            this._UIinventory15[36][index8].set_alpha(1)
        elif this._UIinventory15On[31] == 1:
            this._TRIGGEREDtext = "e"
            this._customEvent_HoleStuffz()
        if save.MenuType2 != 69 and this._GenINFO[52] == 1:
            this._TRIGGEREDtext = "a"
            this._customEvent_CavernStuffz()
            this._GenINFO[52] = 0
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 0
            and save.MenuType2 == 69:
            for index9 in range(10):
                this._DRI = index9
                if this._UIinventory15On[43][floor(this._DRI)] == 1:
                    this._DN1 = min(20, save.Holes[8][floor(max(0, this._DRI))] + 6)
                    if save.Holes[9][floor(this._DRI)] >= 0:
                        AdjustImgInst(
                            "width", this._UIinventory15[43][floor(this._DRI)], -100
                            * round(
                                42
                                * max(
                                    0,
                                    min(
                                        1,
                                        (
                                            Holes("SedimentMax", this._DRI, 0)
                                            - save.Holes[9][floor(this._DRI)]
                                        )
                                        / Holes("SedimentMax", this._DRI, 0)
                                    )
                                ) * this._DN1
                            )
                        )
                        if this._UIinventory15[43][floor(this._DRI)].get_x() / Engine.SCALE < 450:
                            this._TRIGGEREDtext = "ab"
                            this._customEvent_CavernStuffz()
                    else:
                        AdjustImgInst(
                            "width", this._UIinventory15[43][floor(this._DRI)], 100
                            * round(
                                42
                                * max(
                                    min(
                                        (
                                            CustomLists.HolesInfo[21 = SedimentMax][floor(this._DRI)]
                                              - -1
                                            * save.Holes[9][floor(this._DRI)]
                                        )
                                        / CustomLists.HolesInfo[21 = SedimentMax][floor(this._DRI)], 1
                                    ), 0
                                ) * this._DN1
                            )
                        )
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 2:
            e = save.MonsterDefinitionsGET.caveA
            r = 0.6666666666666666 * Holes("AmpDebuff", 1, 0)
            e.Defence = r
            save.MonsterDefinitionsGET.caveA.Damages[0] = Holes("AmpDebuff", 0, 0)
            if this._GenINFO[66] > 0:
                this._GenINFO[66] = max(0, this._GenINFO[66] - 9)
                setYForImage(
                    this._UIinventory15[46][0],
                    round(161 + -6 * Math.sin(0.01745329251994278 * this._GenINFO[66])
                      + 451)
                )
                setYForImage(
                    this._UIinventory15[46][1],
                    round(619 + -6 * Math.sin(0.01745329251994278 * this._GenINFO[66]))
                )
            if this._GenINFO[55] == 1 and this._GenINFO[59] >= Holes("FearMAX", 0, 0):
                this._GenINFO[55] = 0.5
                if this._GenINFO[60] > save.Holes[11][8]:
                    save.Holes[11][8] = this._GenINFO[60]
                    this._GenINFO[97] = 0
                    while save.Holes[11][8] >= Holes("HoundNextOpalScoreReq", 0, 0):
                        save.Holes[7][2] = round(save.Holes[7][2] + 1)
                        this._GenINFO[97] = round(this._GenINFO[97] + 1)
                    e = 0
                    while e < floor(this._GenINFO[97]):
                        s = [e++]
                        runLater(1000 * (1 + 0.2
                          * s[0]), this.actor) with e = s given t:
                            this._DN1 = Holes("createOpal", round((480
                              - 51.5 * (this._GenINFO[97] - 1))
                              + 103 * e[0]), 72)
                runLater(7000, this.actor):
                    this._GenINFO[55] = 0
                e = 0
                r = getActorsOfType(getActorType(1))
                while e < len(r):
                    s = r[e]
                    e += 1
                    if not (null == s or s.dead or s.recycled):
                        if "caveA" == s.ActorEvents_1._MonsterType:
                            save.MonsterHP[floor(s.ActorEvents_1._MonsterID)] = -69.42069
                this._DRI = len(this._GenINFO[65])
                for s in range(floor(this._DRI)):
                    removeImage(this._GenINFO[65][round(this._DRI - (s + 1))][0])
                    this._GenINFO[65].splice(round(this._DRI - (s + 1)), 1)
                runLater(1000, this.actor) given e:
                    moveImageTo(
                        this._UIinventory15[46][0],
                        Player("actor")[0].getX() - 115, 612, 1.2, Easing.quadInOut
                    )
                    runLater(1500, this.actor):
                        moveImageTo(
                            this._UIinventory15[46][0],
                            Player("actor")[0].getX() - 115, 812, 0.7, Easing.quadIn
                        )
                    runLater(2200, this.actor) given e:
                        moveImageBy(this._UIinventory15[46][0], 0, -40, 1.5, Easing.elasticOut)
                        fadeImageTo(this._UIinventory15[46][0], 0, 0.2, Easing.quadOut)
                        save.DummyText = str(DealDmgToPlayer(999999, "none", "none"))
                        save.PlayerHP = 0
            if this._GenINFO[55] == 1:
                this._GenINFO[62] -= 1
                e = 0
                this._DN1 = 0
                r = getActorsOfType(getActorType(1))
                while e < len(r):
                    s = r[e]
                    e += 1
                    if null != s
                        and not s.dead
                        and not s.recycled
                        and "caveA" == s.ActorEvents_1._MonsterType
                        and save.MonsterHP[floor(s.ActorEvents_1._MonsterID)] > 0:
                        this._DN1 = 1
                if this._DN1 == 0:
                    this._GenINFO[62] = -1
                if this._GenINFO[62] < 0:
                    if randomFloat() < 0.1 and Holes("AmpDebuff", 3, 0) > 1:
                        this._GenINFO[64] = 1
                    else:
                        this._GenINFO[64] = 0
                    this._GenINFO[63] += 1
                    this._GenINFO[62] = (this._GenINFO[63] + 200)
                      / (5 * this._GenINFO[63] + 80)
                      * 150
                    save.DummyText3 = "CaveHound"
                    CreateMonster("caveA", 1, randomInt(99, 861))
                    if this._GenINFO[184] == 1:
                        AddStatusToMonster(
                            "StatusSkull3",
                            getLastCreatedActor(), 99999
                        )
                        getLastCreatedActor().setFilter([createHueFilter(45)])
                        this._GenINFO[184] = 0
                    else:
                        if this._GenINFO[64] == 1:
                            AddStatusToMonster(
                                "StatusBuffDmg",
                                getLastCreatedActor(), 99999
                            )
                        if randomFloat() < 0.05 and Holes("AmpDebuff", 5, 0) > 1:
                            AddStatusToMonster(
                                "StatusSkull5",
                                getLastCreatedActor(), 99999
                            )
                            getLastCreatedActor().setFilter([createHueFilter(275)])
                this._DRI = 0
                for s in range(len(this._GenINFO[65])):
                    this._GenINFO[65][round(s - this._DRI)][1] += 1
                    if this._GenINFO[65][round(s - this._DRI)][1] > 250
                        and this._GenINFO[65][round(s - this._DRI)][1] < 100000:
                        this._GenINFO[65][round(s - this._DRI)][1] = 100000
                        moveImageTo(this._GenINFO[65][round(s
                          - this._DRI)][0], 480, 600, 1, Easing.quadIn)
                        fadeImageTo(this._GenINFO[65][round(s
                          - this._DRI)][0], 0, 1.12, Easing.expoIn)
                    if this._GenINFO[65][round(s - this._DRI)][1] > 100093:
                        this._GenINFO[59] += 1
                        this._GenINFO[66] = 180
                        removeImage(this._GenINFO[65][round(s - this._DRI)][0])
                        this._GenINFO[65].splice(round(s - this._DRI), 1)
                        this._DRI = round(this._DRI + 1)
        if this._GenINFO[55] == 1
            and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 3:
            for s in range(3):
                if this._GenINFO[79] > 0.199:
                    this._GenINFO[87][round(1
                      + 2 * s)] = max(0, -0.01
                      + this._GenINFO[87][round(1 + 2 * s)])
                else:
                    this._GenINFO[87][round(1
                      + 2 * s)] = min(1, 0.01
                      + this._GenINFO[87][round(1 + 2 * s)])
            if this._GenINFO[79] <= 0.1 and this._UIinventory15On[50][11] == 1:
                if this._UIinventory15On[50][11] == 1:
                    this._UIinventory15[50][11].set_rotation(5
                      * Trigg("sin", 0.5, 1.15))
                if this._UIinventory15On[50][12] == 1:
                    this._UIinventory15[50][12].set_rotation(5
                      * Trigg("sin", 0.8, 0.95))
            e = 0
            while e < 9:
                s = [e++]
                if this._UIinventory15On[50][round(13 + s[0])] == 1:
                    if this._GenINFO[83][s[0]] == 0:
                        this._UIinventory15[50][round(13
                          + s[0])].set_rotation(23
                          * Trigg("sin", 0.5 + -0.05
                          * s[0], 1.3 + 0.05 * pow(-1, s[0])))
                    elif this._GenINFO[86][round(s[0])] < 1
                        and this._GenINFO[79] == 1.1:
                        this._GenINFO[86][round(s[0])] = min(1, 0.006
                          + this._GenINFO[86][round(s[0])])
                        if this._GenINFO[86][round(s[0])] == 1:
                            this._GenINFO[86][round(s[0])] = 2
                            GrowImgInstREAL(this._UIinventory15[50][round(13
                              + s[0])], 100, 100, 1.5, "Bounce Out")
                            this._UIinventory15[50][round(13 + s[0])].set_rotation(0)
                            spinImageTo(this._UIinventory15[50][round(13
                              + s[0])], 720, 1.1, Easing.quadOut)
                            runLater(700, this.actor) with e = s given n:
                                if this._GenINFO[86][e[0]] > 1:
                                    n = this._UIinventory15[50][round(13
                                      + e[0])].get_y() / Engine.SCALE
                                      - 81
                                    s = this._UIinventory15[50][round(13
                                      + e[0])].get_x() / Engine.SCALE
                                      - 453
                                    this._DN1 = Math.atan2(n, s)
                                    moveImageBy(
                                        this._UIinventory15[50][round(13 + e[0])], 30
                                        * Math.cos(this._DN1), 30
                                        * Math.sin(this._DN1), 0.5, Easing.quadOut
                                    )
                                    runLater(500, this.actor) with e = e given n:
                                        if this._GenINFO[86][e[0]] > 1:
                                            moveImageTo(this._UIinventory15[50][round(13
                                              + e[0])], 453, 81, 0.8, Easing.expoIn)
                                            runLater(800, this.actor) with e = e given n:
                                                if this._GenINFO[86][e[0]] > 1
                                                    and this._GenINFO[86][e[0]] < 3:
                                                    this._GenINFO[86][round(e[0])] = 2.5
                                                    this._GenINFO[77] = max(0, this._GenINFO[77]
                                                      - this._GenINFO[83][round(e[0])])
                                                    if Holes("B_UPG", 25, 1) == 1
                                                        and round(e[0] + 1) == Holes("Bravery_SwordsOwned", 0, 0):
                                                        for index10 in range(round(Holes("Bravery_SwordsOwned", 0, 0) - 1)):
                                                            if not (this._GenINFO[86][index10] < 2.5):
                                                                break
                                                            if index10 == round(Holes("Bravery_SwordsOwned", 0, 0) - 2):
                                                                this._GenINFO[127] = if this._GenINFO[77] == 0 then this._GenINFO[127]
                                                                  + 1 else 0
                                                    this._DN1 = randomInt(30, 150)
                                                    spinImageBy(this._UIinventory15[50][round(13
                                                      + e[0])], randomInt(150, 360)
                                                      * pow(-1, randomInt(1, 2)), 0.5, Easing.linear)
                                                    moveImageBy(
                                                        this._UIinventory15[50][round(13
                                                          + e[0])], 45
                                                        * Math.cos(0.01745329251994278
                                                          * this._DN1), 45
                                                        * Math.sin(0.01745329251994278
                                                          * this._DN1), 0.5, Easing.quadOut
                                                    )
                                                    fadeImageTo(this._UIinventory15[50][round(13
                                                      + e[0])], 0, 0.5, Easing.linear)
                                                    runLater(1000, this.actor) with e = e:
                                                        if this._GenINFO[86][e[0]] > 2
                                                            and this._GenINFO[86][e[0]] < 3:
                                                            setXForImage(this._UIinventory15[50][round(13
                                                              + e[0])], 453)
                                                            setYForImage(this._UIinventory15[50][round(13
                                                              + e[0])], 81)
                                                            this._UIinventory15[50][round(13
                                                              + e[0])].set_rotation(0)
                                                            this._GenINFO[86][round(e[0])] = 3
            if this._UIinventory15On[50][23] == 1:
                AdjustImgInst("width", this._UIinventory15[50][23], 100
                  * round(-472 * (1 - this._GenINFO[77] / this._GenINFO[78])))
                if this._GenINFO[79] == 1.1 and this._GenINFO[77] <= 0:
                    this._GenINFO[91][0] = -1
                    this._GenINFO[91][1] = -1
                    this._DN1 = -1
                    this._GenINFO[91][2] = -1
                    for index11 in range(3):
                        while this._DN1 == this._GenINFO[91][0]
                            or this._DN1 == this._GenINFO[91][1]
                            or this._DN1 == this._GenINFO[91][2]:
                            this._DN1 = randomInt(0, floor(min(9, 2
                              + (min(1, this._GenINFO[76] / 2) + (min(3, this._GenINFO[76] / 4) + min(3, floor(pow(randomFloat(), 2) * this._GenINFO[76] / 15)))))))
                        this._GenINFO[91][index11] = this._DN1
                        this._GenINFO[91][index11
                          + 3] = floor(max(1, (1
                          + this._GenINFO[76] / 5
                          + randomFloat()) * this._GenINFO[85]))
                        this._GenINFO[91][index11
                          + 3] = floor(this._GenINFO[91][index11
                          + 3] * Holes("AllMonuments_BonusLVs", 0, 0))
                        if index11 == 0
                            and randomFloat() < Holes("Bravery_OpalRewardChanceDEC", 0, 0) * pow(0.5, this._GenINFO[84][10]):
                            this._GenINFO[91][index11] = 10
                            this._GenINFO[91][index11 + 3] = 1
                        if randomFloat() < Holes("Bravery_BlueChestChanceDEC", 0, 0):
                            this._GenINFO[91][index11 + 6] = 1
                            this._GenINFO[91][index11
                              + 3] = round(2 * this._GenINFO[91][index11 + 3])
                        else:
                            this._GenINFO[91][index11 + 6] = 0
                    this._GenINFO[86][0] = 4
                    this._GenINFO[86][1] = 4
                    this._GenINFO[86][2] = 4
                    this._GenINFO[86][3] = 4
                    this._GenINFO[86][4] = 4
                    this._GenINFO[86][5] = 4
                    this._GenINFO[86][6] = 4
                    this._GenINFO[86][7] = 4
                    this._GenINFO[86][8] = 4
                    this._GenINFO[79] = 1.2
                    this._TRIGGEREDtext = "e4"
                    this._customEvent_CavernStuffz()
                    runLater(300, this.actor):
                        this._TRIGGEREDtext = "e5"
                        this._customEvent_CavernStuffz()
                        this._GenINFO[79] = 1.9
                    runLater(2000, this.actor):
                        this._GenINFO[79] = 2
            if this._GenINFO[79] == 2:
                for index12 in range(3):
                    if this._UIinventory15On[50][round(55 + index12)] == 1:
                        AdjustImgInst(
                            "width", this._UIinventory15[50][round(55 + index12)], 95
                              + 7
                            * Trigg("sin", 0.5 + -0.05
                              * index12, 1.3 + 0.05
                              * pow(-1, index12))
                        )
                        AdjustImgInst(
                            "height", this._UIinventory15[50][round(55 + index12)], 95
                              + 7
                            * Trigg("sin", 0.5 + -0.05
                              * index12, 1.3 + 0.05
                              * pow(-1, index12))
                        )
            if this._GenINFO[79] == 1.1:
                this._DN3 = this._GenINFO[77]
                for s in range(floor(Holes("Bravery_SwordsOwned", 0, 0))):
                    if this._GenINFO[86][s] < 2.5:
                        this._DN3 -= Holes("Bravery_MaxDMG", 0, 0)
                for s in range(floor(Holes("Bravery_SwordsOwned", 0, 0))):
                    if this._GenINFO[86][s] < 2.5:
                        this._DN3 = 0
                if this._GenINFO[77] > 0
                    and this._GenINFO[89] > 0
                    and this._GenINFO[77] + (this._GenINFO[83][floor(this._GenINFO[88])] - Holes("Bravery_MaxDMG", 0, 0)) <= 0:
                    this._DN3 = 0
                if this._DN3 > 0:
                    if this._GenINFO[90] > 0:
                        this._GenINFO[90] = round(this._GenINFO[90] - 1)
                        this._GenINFO[77] = this._GenINFO[78]
                        this._GenINFO[89] = this._GenINFO[92]
                        for index13 in range(floor(Holes("Bravery_SwordsOwned", 0, 0))):
                            this._DN1 = index13
                            this._GenINFO[83][round(this._DN1)] = 0
                            this._GenINFO[86][round(this._DN1)] = 0
                            this._GenINFO[86][round(9
                              + this._DN1)] = randomFloatBetween(0.2, 1)
                            GrowImgInstREAL(this._UIinventory15[50][round(13
                              + this._DN1)], 100, 100, 0.5, "none")
                            this._UIinventory15[50][round(13 + this._DN1)].set_alpha(0)
                            this._UIinventory15[50][round(13
                              + this._DN1)].set_rotation(0)
                            moveImageTo(
                                this._UIinventory15[50][round(13 + this._DN1)],
                                round(450 - 51.5 * (Holes("Bravery_SwordsOwned", 0, 0)
                                  - 1) + 103 * this._DN1), 158, 0.01, Easing.linear
                            )
                            fadeImageTo(this._UIinventory15[50][round(13
                              + this._DN1)], 1, 0.2, Easing.linear)
                    else:
                        this._GenINFO[127] = 0
                        this._GenINFO[79] = 0.25
                        for index14 in range(len(this._UIinventory15[50])):
                            if this._UIinventory15On[50][index14] == 1:
                                fadeImageTo(this._UIinventory15[50][index14], 0, 1, Easing.linear)
                        runLater(1500, this.actor) given e:
                            for n in range(len(this._UIinventory15[50])):
                                if this._UIinventory15On[50][n] == 1:
                                    removeImage(this._UIinventory15[50][n])
                            this._GenINFO[75] = CustomLists.HolesInfo[35][randomInt(0, 9)]
                            e = 0
                            while e < len(str(this._GenINFO[75])):
                                n = [e++]
                                runLater(30 * n[0], this.actor) with e = n:
                                    if len(str(this._GenINFO[74])) == e[0]:
                                        this._GenINFO[74] = str(this._GenINFO[74])
                                          + str(this._GenINFO[75]).charAt(e[0])
                        runLater(3000, this.actor) given e:
                            this._GenINFO[55] = 0
                            this._GenINFO[79] = 0
                            if save.OptionsListAccount[316] == 0:
                                save.DummyText3 = "KillDialogueEarly"
                                save.DummyNumber = 10
                                save.DummyText = str(DialogueETC("Lava_Flame2", "When_the_story_ends_in_defeat,_you_don't_keep_ANY_bonuses!_You_have_to_RUN_to_keep_them..._I'll_give_you_another_try!", getScreenX()
                                  + 80, getScreenY() + 120))
                                save.OptionsListAccount[316] = 1
                                save.Holes[11][11] = 72001
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 4
            and save.MenuType2 == 69:
            this._GenINFO[101] -= 1
            if this._GenINFO[101] < 0:
                AdjustImgInst(
                    "height", this._UIinventory15[42][2], 100
                    * min(
                        save.Holes[18][floor(2 * save.Holes[11][19])]
                        / Holes(
                            "BellEXPreq",
                            save.Holes[11][19], 0
                        ), 1
                    )
                )
            for index15 in range(12):
                if save.Holes[17][index15] <= 0:
                    this._UIinventory15[43][index15].set_alpha(0)
            if save.Holes[18][floor(2 * save.Holes[11][19])] < Holes("BellEXPreq", save.Holes[11][19], 0):
                this._UIinventory15[42][4].set_alpha(0.4)
                AdjustImgInst("width", this._UIinventory15[42][4], 100)
                AdjustImgInst("height", this._UIinventory15[42][4], 100)
            else:
                this._UIinventory15[42][4].set_alpha(1)
                AdjustImgInst(
                    "width", this._UIinventory15[42][4], 110 + 20
                    * Trigg("sin", 1, 1.3)
                )
                AdjustImgInst(
                    "height", this._UIinventory15[42][4], 110 + 20
                    * Trigg("sin", 1, 1.3)
                )
            if isMouseDown() and IsXYmouseWithinBounds(17, 150, 25, 166) == 1:
                this._GenINFO[211] += 1
                if this._GenINFO[211] > 50:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz3()
                    this._GenINFO[211] = 38
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 5
            and save.MenuType2 == 69:
            for s in range(floor(Holes("StringSlots", 0, 0))):
                this._GenINFO[103][s] -= 1
            if isMouseDown():
                if IsXYmouseWithinBounds(0, 960, 46, 182) == 1
                    and this._GenINFO[105] == 0:
                    for index16 in range(floor(Holes("StringSlots", 0, 0))):
                        if getMouseX() != this._GenINFO[104]
                            and (Holes("StringXpos", index16, 0) >= this._GenINFO[104] and Holes("StringXpos", index16, 0) <= getMouseX() or Holes("StringXpos", index16, 0) >= getMouseX() and Holes("StringXpos", index16, 0) <= this._GenINFO[104])
                            and this._GenINFO[103][index16] <= 0:
                            this._TRIGGEREDtext = "f" + index16
                            this._customEvent_CavernStuffz()
                this._GenINFO[104] = getMouseX()
            for s in range(floor(Holes("StringTypesOwned", 0, 0))):
                if save.Holes[19][round(2 * s + 1)] >= Holes("HarpStringExpREQ", s, 0):
                    save.Holes[19][round(2 * s + 1)] -= Holes("HarpStringExpREQ", s, 0)
                    save.Holes[19][round(2 * s)] += 1
                    this._GenINFO[108] = -100
            this._GenINFO[108] -= 1
            if this._GenINFO[108] < 0:
                for index17 in range(floor(Holes("StringTypesOwned", 0, 0))):
                    GrowImgInstREAL(
                        this._UIinventory15[43][2 * index17 + 1], -100
                        * round(
                            134
                            * max(
                                0, 1
                                - save.Holes[19][round(2 * index17 + 1)]
                                / Holes("HarpStringExpREQ", index17, 0)
                            )
                        ), 100, 1, "Normal Out"
                    )
                this._GenINFO[108] = 80
            this._DRI = len(this._GenINFO[107])
            for s in range(floor(this._DRI)):
                this._GenINFO[107][round(this._DRI - (s + 1))][1] -= 1
                if this._GenINFO[107][round(this._DRI - (s + 1))][1] > 100
                    and this._GenINFO[107][round(this._DRI - (s + 1))][1] < 200:
                    this._GenINFO[107][round(this._DRI - (s + 1))][1] = 100
                    fadeImageTo(this._GenINFO[107][round(this._DRI
                      - (s + 1))][3], 0, 1, Easing.linear)
                if this._GenINFO[107][round(this._DRI - (s + 1))][1] <= 0:
                    removeImage(this._GenINFO[107][round(this._DRI - (s + 1))][3])
                    this._GenINFO[107].splice(round(this._DRI - (s + 1)), 1)
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 6
            and save.MenuType2 == 69:
            this._DT1 = "687,252,739,251,792,240,780,175,931,197,884,69,584,121,688,55,488,85,347,141,291,57,204,153,83,89,4,179"
            this._DL1 = this._DT1.split(",")
            for s in range(14):
                setYForImage(
                    this._UIinventory15[42][s], 9
                    * Trigg("sin", 0.38 * s, 1) - 75 + this._DT1.split(",")[2 * s + 1]
                )
            if this._GenINFO[115] >= 0:
                if save.Holes[11][25] >= Holes("LampWishCost", this._GenINFO[115], 0):
                    this._UIinventory15[44][1].set_alpha(1)
                    AdjustImgInst(
                        "width", this._UIinventory15[44][1], 110 + 20
                        * Trigg("sin", 1, 1.3)
                    )
                    AdjustImgInst(
                        "height", this._UIinventory15[44][1], 110 + 20
                        * Trigg("sin", 1, 1.3)
                    )
                else:
                    if this._UIinventory15[44][1].get_alpha() > 0.6:
                        GrowImgInstREAL(this._UIinventory15[44][1], 100, 100, 0.5, "none")
                    this._UIinventory15[44][1].set_alpha(0.6)
            else:
                this._UIinventory15[44][1].set_alpha(0)
                AdjustImgInst("width", this._UIinventory15[42][4], 100)
                AdjustImgInst("height", this._UIinventory15[42][4], 100)
            for s in range(12):
                if save.Holes[11][24] >= s:
                    setYForImage(
                        this._UIinventory15[45][s], 4
                        * Trigg("sin", 0.38 * s, 0.8)
                        + round(CustomLists.HolesInfo[48][2 * s + 1] - 10)
                    )
                    if s == this._GenINFO[115]:
                        this._UIinventory15[45][s].set_alpha(1)
                    elif this._GenINFO[115] >= 0:
                        this._UIinventory15[45][s].set_alpha(round(35
                          + 10 * Trigg("sin", 0.82 * s, 0.5))
                          / 100)
                        this._GenINFO[116][s] = 1
                    elif this._GenINFO[116][s] == 1:
                        this._UIinventory15[45][s].set_alpha(round(85
                          + 15 * Trigg("sin", 0.82 * s, 0.5))
                          / 100)
                    elif 100 * this._UIinventory15[45][s].get_alpha() >= 85 + 15 * Trigg("sin", 0.82 * s, 0.5):
                        this._GenINFO[116][s] = 1
                else:
                    this._UIinventory15[45][s].set_alpha(0)
            for s in range(len(this._UIinventory15[43])):
                this._UIinventory15[43][s].set_alpha(round(100
                  * min(this._UIinventory15[44][0].get_alpha(), Trigg("sin", 0.13 * s, 1 + 0.005 * s)))
                  / 100)
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 8
            and save.MenuType2 == 69:
            for s in range(len(this._UIinventory15[43])):
                if Holes("CanFightMatriarch", 0, 0) == 1
                    and Trigg("sin", 0.13 * s, 0.7 + 0.005 * s) > 0
                    and Trigg("cos", 0.13 * s, 0.7 + 0.005 * s) > 0:
                    this._UIinventory15[43][s].set_alpha(round(100
                      * Trigg("cos", 0.13 * s, 0.7 + 0.005 * s))
                      / 100)
                else:
                    this._UIinventory15[43][s].set_alpha(0)
                setYForImage(
                    this._UIinventory15[43][s], 133 - 32 * (1 + s / 80)
                    * Trigg("sin", 0.13 * s, 0.7 + 0.005 * s)
                )
            if Holes("CanFightMatriarch", 0, 0) == 1:
                this._UIinventory15[42][2].set_alpha(1)
                setYForImage(
                    this._UIinventory15[42][2], 99 - 5
                    * Trigg("sin", 0, 1)
                )
            else:
                this._UIinventory15[42][2].set_alpha(0.4)
                setYForImage(this._UIinventory15[42][2], 124)
            if Holes("MushKillsLeft", 0, 0) != this._GenINFO[117]:
                this._GenINFO[117] = Holes("MushKillsLeft", 0, 0)
                this._TRIGGEREDtext = "c"
                this._customEvent_CavernStuffz2()
            for s in range(len(this._UIinventory15[44])):
                setYForImage(
                    this._UIinventory15[44][s],
                    round(91 + 2 * Trigg("sin", -0.06 * s, 1.2))
                )
                if Holes("MushKillsLeft", 0, 0) <= 0:
                    this._UIinventory15[44][s].set_alpha(0)
        if this._GenINFO[55] == 1
            and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 9:
            if this._UIinventory15On[51][6] == 1:
                this._DN1 = (this._UIinventory15[51][6].get_x() / Engine.SCALE - 844)
                  / 80 * 720
                if this._DN1 > 2 and this._GenINFO[139] < 0.5:
                    setYForImage(
                        this._UIinventory15[51][6], 225
                        - this._UIinventory15[51][6].get_height()
                          / Engine.SCALE / 3 - 15
                        * abs(Math.sin(0.01745329251994278 * this._DN1))
                    )
            if this._GenINFO[139] > 0
                and this._GenINFO[133] >= 0
                and this._GenINFO[139] < 2:
                this._GenINFO[142] -= 1
                if this._GenINFO[142] < 0:
                    this._GenINFO[142] = max(1, 8
                      - abs(this._GenINFO[133] - len(this._UIinventory15[52]))
                      / 5)
                    if this._GenINFO[133] > len(this._UIinventory15[52]):
                        this._DN3 = len(this._UIinventory15[52])
                          - 100 * floor(len(this._UIinventory15[52]) / 100)
                        this._DN1 = round(17 + 9.58
                          * (this._DN3 - 20 * floor(this._DN3 / 20)))
                        this._DN2 = round(138 + 17 * floor(this._DN3 / 20))
                        if floor(len(this._UIinventory15[52]) / 100) >= 2:
                            this._UIinventory15[52].push(addImgInst("HoleJusticeObj2.png"))
                        elif floor(len(this._UIinventory15[52]) / 100) == 1:
                            this._UIinventory15[52].push(addImgInst("HoleJusticeObj1.png"))
                        else:
                            this._UIinventory15[52].push(addImgInst("HoleJusticeObj0.png"))
                        this._UIinventory15[52][round(len(this._UIinventory15[52])
                          - 1)].set_alpha(0)
                        attachImageToActor(
                            this._UIinventory15[52][round(len(this._UIinventory15[52])
                              - 1)],
                            save.OriginPixelActor[7], floor(this._DN1), floor(this._DN2), 1
                        )
                        fadeImageTo(this._UIinventory15[52][round(len(this._UIinventory15[52])
                          - 1)], 1, 0.4, Easing.quadOut)
                        moveImageBy(this._UIinventory15[52][round(len(this._UIinventory15[52])
                          - 1)], 0, 15, 0.8, Easing.quadOut)
                    elif this._GenINFO[133] < len(this._UIinventory15[52]):
                        removeImage(this._UIinventory15[52][round(len(this._UIinventory15[52])
                          - 1)])
                        this._UIinventory15[52].splice(round(len(this._UIinventory15[52])
                          - 1), 1)
            if this._GenINFO[139] == 2.5:
                for index18 in range(3):
                    if this._UIinventory15On[51][round(10 + index18)] == 1:
                        AdjustImgInst(
                            "width", this._UIinventory15[51][round(10 + index18)], 95
                              + 7
                            * Trigg("sin", 0.5 + -0.05
                              * index18, 1.3 + 0.05
                              * pow(-1, index18))
                        )
                        AdjustImgInst(
                            "height", this._UIinventory15[51][round(10 + index18)], 95
                              + 7
                            * Trigg("sin", 0.5 + -0.05
                              * index18, 1.3 + 0.05
                              * pow(-1, index18))
                        )
        this._DN4 = len(this._GenINFO[177])
        for s in range(floor(this._DN4)):
            this._DRI = round(this._DN4 - (s + 1))
            if this._GenINFO[177][floor(this._DRI)][6] == 0:
                this._GenINFO[177][floor(this._DRI)][1] -= 0.01
                this._GenINFO[177][floor(this._DRI)][4] += this._GenINFO[177][floor(this._DRI)][2]
                  / 8
                this._GenINFO[177][floor(this._DRI)][5] += this._GenINFO[177][floor(this._DRI)][3]
                  / 8
                this._GenINFO[177][floor(this._DRI)][3] += 0.25
                setXForImage(this._GenINFO[177][floor(this._DRI)][0], this._GenINFO[177][floor(this._DRI)][4])
                setYForImage(this._GenINFO[177][floor(this._DRI)][0], this._GenINFO[177][floor(this._DRI)][5])
            if this._GenINFO[177][floor(this._DRI)][6] == 1:
                this._GenINFO[177][floor(this._DRI)][1] -= 0.01
                this._GenINFO[177][floor(this._DRI)][4] += this._GenINFO[177][floor(this._DRI)][2]
                  / 8
                this._GenINFO[177][floor(this._DRI)][5] += this._GenINFO[177][floor(this._DRI)][3]
                  / 8
                this._GenINFO[177][floor(this._DRI)][3] += 0.5
                setXForImage(this._GenINFO[177][floor(this._DRI)][0], this._GenINFO[177][floor(this._DRI)][4])
                setYForImage(this._GenINFO[177][floor(this._DRI)][0], this._GenINFO[177][floor(this._DRI)][5])
                if this._GenINFO[177][floor(this._DRI)][5] > 614 + 3 * CustomLists.HolesInfo[64][floor(Holes("JarAesthetic", 0, 0))]
                    and this._GenINFO[177][floor(this._DRI)][3] > 0
                    and this._GenINFO[177][floor(this._DRI)][1] > 0.4:
                    this._GenINFO[177][floor(this._DRI)][1] = 0.39
                    fadeImageTo(this._GenINFO[177][floor(this._DRI)][0], 0, 0.2, Easing.linear)
                    GrowImgInstREAL(this._GenINFO[177][floor(this._DRI)][0], 0, 0, 0.2, "None")
            if not (this._GenINFO[177][floor(this._DRI)][6] != 2
                and this._GenINFO[177][floor(this._DRI)][6] != 3):
                this._GenINFO[177][floor(this._DRI)][1] -= 0.01
                this._GenINFO[177][floor(this._DRI)][4] += this._GenINFO[177][floor(this._DRI)][2]
                  / 8
                this._GenINFO[177][floor(this._DRI)][5] += this._GenINFO[177][floor(this._DRI)][3]
                  / 8
                this._GenINFO[177][floor(this._DRI)][3] = min(0, this._GenINFO[177][floor(this._DRI)][3]
                  + 0.1)
                if this._GenINFO[177][floor(this._DRI)][6] == 3:
                    this._GenINFO[177][floor(this._DRI)][3] = min(0, this._GenINFO[177][floor(this._DRI)][3]
                      + 0.04)
                setXForImage(this._GenINFO[177][floor(this._DRI)][0], this._GenINFO[177][floor(this._DRI)][4])
                setYForImage(this._GenINFO[177][floor(this._DRI)][0], this._GenINFO[177][floor(this._DRI)][5])
                if this._GenINFO[177][floor(this._DRI)][1] < 1.5
                    and this._GenINFO[177][floor(this._DRI)][1] > 1.4:
                    this._GenINFO[177][floor(this._DRI)][1] = 1.39
                    if this._GenINFO[177][floor(this._DRI)][6] == 2:
                        GrowImgInstREAL(this._GenINFO[177][floor(this._DRI)][0], 0, 0, 2, "Bounce InOut")
                    elif this._GenINFO[177][floor(this._DRI)][6] == 3:
                        GrowImgInstREAL(this._GenINFO[177][floor(this._DRI)][0], 300, 300, 2, "Bounce Out")
                        fadeImageTo(this._GenINFO[177][floor(this._DRI)][0], 0, 0.4, Easing.quadOut)
            if this._GenINFO[177][floor(this._DRI)][1] < 0:
                removeImage(this._GenINFO[177][floor(this._DRI)][0])
                this._GenINFO[177].splice(floor(this._DRI), 1)
```

**Uses:** `AddStatusToMonster`, `AdjustImgInst`, `CreateMonster`, `DealDmgToPlayer`, `DialogueETC`, `GamingStatType`, `GrowImgInstREAL`, `Holes`, `Holes2`, `IsXYmouseWithinBounds`, `Player`, `Trigg`, `_customEvent_CavernStuffz`, `_customEvent_CavernStuffz2`, `_customEvent_CavernStuffz3`, `_customEvent_HoleStuffz`, `addImgInst`, `charAt`, `getLOG`, `getX`, `get_alpha`, `get_height`, `get_scaleX`, `get_x`, `get_y`, `indexOf`, `push`, `setFilter`, `set_alpha`, `set_rotation`, `splice`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `DummyNumber`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `Holes`, `Jars`, `MenuType2`, `MonsterDefinitionsGET`, `MonsterHP`, `OptionsListAccount`, `OriginPixelActor`, `PlayerHP`, `PopupType`, `UserInfo`  

### _event_13

**Inputs:** `e`

**Tables:** `HolesInfo[66][*]`

```python
if this.wrapper.enabled and save.CurrentMap == 216:
    if save.MenuType2 == 68:
        e = save.OtherPlayers
        if not (e[str(save.UserInfo[0])].getY() > 500 or not isMouseDown()):
            this._GenINFO[178] += 1
            if this._GenINFO[178] > 36:
                this._GenINFO[178] = 27
                if Holes("OpalsOwnedToInvest", 0, 0) > 0
                    and IsXYmouseWithinBounds(693, 769, 0, 41) == 1
                    and this._GenINFO[70] == 1:
                    save.Holes[3][floor(this._GenINFO[42])] += 1
                    if Holes("OpalsOwnedToInvest", 0, 0) < 101
                        and round(3 + Holes("OpalsOwnedToInvest", 0, 0)) < len(this._UIinventory15[48]):
                        setOrderForImage(
                            this._UIinventory15[48][round(3
                              + Holes("OpalsOwnedToInvest", 0, 0))],
                            getOrderForImage(this._UIinventory15[34])
                        )
                        moveImageTo(
                            this._UIinventory15[48][round(3
                              + Holes("OpalsOwnedToInvest", 0, 0))], 722, 107, 1, Easing.quadOut
                        )
                        fadeImageTo(
                            this._UIinventory15[48][round(3
                              + Holes("OpalsOwnedToInvest", 0, 0))], 0, 0.94, Easing.expoIn
                        )
                        GrowImgInstREAL(
                            this._UIinventory15[48][round(3
                              + Holes("OpalsOwnedToInvest", 0, 0))], 0, 0, 1, "Strong In"
                        )
                    this._TRIGGEREDtext = "d"
                    this._customEvent_CavernStuffz()
                    if Holes("OpalsOwnedToInvest", 0, 0) <= 0:
                        setFilterForImage(
                            this._UIinventory15[48][3],
                            createBrightnessFilter(-30)
                        )
    if save.MenuType2 == 69
        and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 14:
        if this._GenINFO[182] != save.Holes[11][56]:
            this._GenINFO[182] = save.Holes[11][56]
            for s in range(len(this._UIinventory15On[44])):
                if this._UIinventory15On[44][s] == 1:
                    removeImage(this._UIinventory15[44][s])
            this._UIinventory15[44] = []
            this._UIinventory15On[44] = []
            this._UIinventory15[44].push(addImgInst("Quest94_x1.png"))
            this._DN4 = 30
            if save.Holes[11][56] > 9999999:
                this._DT3 = "9,999,999"
            else:
                this._DT3 = str(CommaNotation(save.Holes[11][56]))
            for s in range(len(this._DT3)):
                if "," == this._DT3.charAt(s):
                    this._UIinventory15[44].push(addImgInst("comma_c.png"))
                    this._DN4 += 6
                else:
                    this._UIinventory15[44].push(addImgInst(this._DT3.charAt(s)
                      + "_c.png"))
                    this._DN4 += 11
            this._DN4 = 217 - this._DN4 / 2
            e = 0
            while e < len(this._UIinventory15[44]):
                s = e
                e += 1
                if s == 0:
                    attachImageToActor(this._UIinventory15[44][s], this.actor, round(this._DN4
                      - 1), 98, 1)
                else:
                    attachImageToActor(
                        this._UIinventory15[44][s], this.actor, round(this._DN4),
                        round(107 + 4 * Trigg("sin", -0.07 * s, 1.3)), 1
                    )
                if s == 0:
                    this._DN4 += 30
                elif "," == this._DT3.charAt(floor(max(0, s - 1))):
                    this._DN4 += 6
                else:
                    this._DN4 += 11
                this._UIinventory15On[44].push(1)
        e = 0
        while e < len(this._UIinventory15[44]):
            s = e
            e += 1
            if s != 0:
                setYForImage(
                    this._UIinventory15[44][s],
                    round(107 + 2.3 * Trigg("sin", -0.07 * s, 1.3))
                )
        for s in range(len(this._UIinventory15[43])):
            if Holes("CanWeAffordTemple", floor(s / 30), 0) == 1:
                this._UIinventory15[43][s].set_alpha(round(100
                  * Trigg("cos", 0.13 * s, 0.7 + 0.005 * s))
                  / 100)
            else:
                this._UIinventory15[43][s].set_alpha(0)
            setYForImage(
                this._UIinventory15[43][s], 106
                  - 32 * (1 + (s - 30 * floor(s / 30)) / 35)
                * Trigg("sin", 0.13 * s, 0.7 + 0.005 * s)
            )
    if save.MenuType2 == 69
        and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 10:
        for s in range(len(this._UIinventory15On[43])):
            if save.Holes[25][s] != this._GenINFO[181][s]:
                this._GenINFO[181][s] = save.Holes[25][s]
                if this._UIinventory15On[43][s] == 1:
                    removeImage(this._UIinventory15[43][s])
                this._UIinventory15[43][s] = addImgInst("PetTerritoryBar"
                  + CustomLists.HolesInfo[66][floor(save.Holes[25][s])]
                  + ".png")
                attachImageToActor(this._UIinventory15[43][s], this.actor, 388, round(70
                  + 57 * s), 1)
                this._UIinventory15On[43][s] = 1
            if this._UIinventory15On[43][s] == 1:
                AdjustImgInst(
                    "width", this._UIinventory15[43][s], 100
                    * floor(
                        183
                        * min(
                            1,
                            save.Holes[25][round(s + 3)]
                            / ceil(Holes("JarProductionREQ", round(save.Holes[25][s]), 0))
                        )
                    )
                )
        for s in range(40):
            if this._UIinventory15On[44][s] == 0 and save.Holes[24][s] >= 1:
                if s < 16:
                    attachImageToActor(this._UIinventory15[44][s], this.actor, round(18
                      + 41 * (s - 8 * floor(s / 8))), round(110
                      + 41 * floor(s / 8)), 1)
                    this._UIinventory15On[44][s] = 1
                elif Holes("JarExtraUI", 2, 0) == 1:
                    attachImageToActor(this._UIinventory15[44][s], this.actor, round(616
                      + 41 * (s - 8 * floor(s / 8))), round(66
                      + 41 * floor((s - 16) / 8)), 1)
                    this._UIinventory15On[44][s] = 1
    if this._GenINFO[55] == 1
        and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 12:
        if this._GenINFO[193] < 2:
            if this._GenINFO[204] == 1:
                this._GenINFO[195] -= 0.016666666666666666
            AdjustImgInst(
                "width", this._UIinventory15[67][90], -100
                * floor(455 * (1 - min(1, max(0, this._GenINFO[195] / Holes("W_timePerMatch", 0, 0)))))
            )
            if this._GenINFO[195] < 0:
                this._GenINFO[195] = Holes("W_timePerMatch", 0, 0)
                this._GenINFO[194] = round(this._GenINFO[194] - 1)
            if this._GenINFO[194] <= 0:
                e = 0
                while e < 44:
                    s = [e++]
                    runLater(40 * s[0], this.actor) with e = s:
                        spinImageBy(this._UIinventory15[67][e[0]], randomInt(300, 550), 1, Easing.linear)
                        fadeImageTo(this._UIinventory15[67][e[0]], 0, 0.5, Easing.quadOut)
                        spinImageBy(this._UIinventory15[67][round(44
                          + e[0])], randomInt(300, 550), 1, Easing.linear)
                        fadeImageTo(this._UIinventory15[67][round(44
                          + e[0])], 0, 0.5, Easing.quadOut)
                this._GenINFO[193] = 2.9
                this._GenINFO[209] = round(1
                  + this._GenINFO[196] + (this._GenINFO[196]
                  / 5 + min(3, this._GenINFO[196])))
                if this._GenINFO[210] == 1:
                    this._GenINFO[209] = 0
                runLater(2300, this.actor):
                    this._GenINFO[193] = 3
                    if this._GenINFO[210] == 1:
                        this._TRIGGEREDtext = "f4"
                        if this._GenINFO[196] > save.OptionsListAccount[353]:
                            save.OptionsListAccount[353] = this._GenINFO[196]
                    else:
                        this._TRIGGEREDtext = "f3"
                    this._customEvent_CavernStuffz3()
            e = 0
            while e < 44 and (n = e++, this._GenINFO[198][n] != 0):
                if n == 43:
                    this._GenINFO[194] = round(this._GenINFO[194]
                      + Holes("W_attemptsGainPerRound", 0, 0))
                    if Holes("StudyBolaiaBonuses", 12, 99) == 1
                        and Holes("W_instamatches", 0, 0) >= 1
                        and this._GenINFO[200] == 0:
                        this._GenINFO[200] = round(this._GenINFO[200] + 1)
                    this._GenINFO[193] = 2
                    n = 0
                    while n < 44:
                        s = [n++]
                        runLater(40 * s[0], this.actor) with e = s:
                            fadeImageTo(this._UIinventory15[67][e[0]], 0, 0.5, Easing.quadOut)
                            fadeImageTo(this._UIinventory15[67][round(44
                              + e[0])], 0, 0.5, Easing.quadOut)
                    runLater(3000, this.actor):
                        this._GenINFO[193] = 0
                        this._GenINFO[195] = Holes("W_timePerMatch", 0, 0)
                        this._GenINFO[196] = round(this._GenINFO[196] + 1)
                        this._GenINFO[199] = -1
                        this._GenINFO[203] = -1
                        this._GenINFO[204] = 0
                        this._TRIGGEREDtext = "f2"
                        this._customEvent_CavernStuffz3()
        if this._GenINFO[193] == 1 and this._GenINFO[199] >= 0:
            if this._GenINFO[199] != this._GenINFO[203]:
                this._GenINFO[203] = this._GenINFO[199]
                this._UIinventory15[67][99].set_alpha(0)
                fadeImageTo(this._UIinventory15[67][99], 1, 0.5, Easing.linear)
                setXForImage(this._UIinventory15[67][99], round(10
                  + 85 * (this._GenINFO[199] - 11 * floor(this._GenINFO[199] / 11))))
                setYForImage(this._UIinventory15[67][99], round(52
                  + 98 * floor(this._GenINFO[199] / 11)))
        else:
            this._UIinventory15[67][99].set_alpha(0)
        for n in range(44):
            if this._GenINFO[202][n] >= 1:
                if not (this._GenINFO[202][n] == 1016 and this._GenINFO[193] == 1):
                    this._GenINFO[202][n] = round(this._GenINFO[202][n] + 1)
                if this._GenINFO[202][n] == 2:
                    GrowImgInstREAL(this._UIinventory15[67][n], 5, 100, 0.1, "None")
                if this._GenINFO[202][n] == 16:
                    GrowImgInstREAL(this._UIinventory15[67][n], 100, 100, 0.1, "None")
                    GrowImgInstREAL(this._UIinventory15[67][n
                      + 44], 100, 100, 0.1, "None")
                if this._GenINFO[202][n] == round(138 + 50 * this._GenINFO[210]):
                    if this._GenINFO[198][n] == 1:
                        this._GenINFO[202][n] = 9999
                    else:
                        GrowImgInstREAL(this._UIinventory15[67][n], 5, 100, 0.1, "None")
                        GrowImgInstREAL(this._UIinventory15[67][n
                          + 44], 0, 100, 0.1, "None")
                if this._GenINFO[202][n] == round(152 + 50 * this._GenINFO[210]):
                    GrowImgInstREAL(this._UIinventory15[67][n], 100, 100, 0.1, "None")
                    this._GenINFO[202][n] = 0
                if this._GenINFO[202][n] == 1001:
                    GrowImgInstREAL(this._UIinventory15[67][n], 5, 100, 0.1, "None")
                if this._GenINFO[202][n] == 1015:
                    GrowImgInstREAL(this._UIinventory15[67][n], 100, 100, 0.1, "None")
                    GrowImgInstREAL(this._UIinventory15[67][n
                      + 44], 100, 100, 0.1, "None")
                if this._GenINFO[202][n] == round(1150 + 50 * this._GenINFO[210]):
                    if this._GenINFO[198][n] == 1:
                        this._GenINFO[202][n] = 9999
                    else:
                        GrowImgInstREAL(this._UIinventory15[67][n], 5, 100, 0.1, "None")
                        GrowImgInstREAL(this._UIinventory15[67][n
                          + 44], 0, 100, 0.1, "None")
                if this._GenINFO[202][n] == round(1164 + 50 * this._GenINFO[210]):
                    GrowImgInstREAL(this._UIinventory15[67][n], 100, 100, 0.1, "None")
                    this._GenINFO[202][n] = 0
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `GrowImgInstREAL`, `Holes`, `IsXYmouseWithinBounds`, `Trigg`, `_customEvent_CavernStuffz`, `_customEvent_CavernStuffz3`, `addImgInst`, `charAt`, `getY`, `indexOf`, `push`, `set_alpha`  
**Reads:** `CurrentMap`, `CustomLists`, `GetPlayersUsernames`, `Holes`, `MenuType2`, `OptionsListAccount`, `OtherPlayers`, `UserInfo`  

### _event_4

**Inputs:** `e`

**Tables:** `CompanionDB[*][0]`, `GrimoireUpg`, `UpgradeVault`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 72:
        if save.OptionsListAccount[404] == 1 and this._UIinventory15On[61] == 2:
            save.OptionsListAccount[404] = 0
            this._UIinventory15[61].set_alpha(0)
        if this._UIinventory15On[58] == 0:
            if save.Lv0[0] >= 20 and save.UpgVault[6] == 0:
                save.DummyText3 = "KillDialogueEarly"
                save.DummyNumber = 7
                save.DummyText2 = str(DialogueETC("Lava_Flame2", "Scroll_down,_there's_more!", round(getScreenX()
                  + 960), round(getScreenY())))
            PlaySound("aCoins")
            e = cache.DNSM
            if cache.DNSM.VaultKillzTOT is set:
                deletee.VaultKillzTOT
            this._UIinventory15[58] = addImgInst("VaultBG.png")
            attachImageToActor(this._UIinventory15[58], this.actor, 4, 2, 1)
            this._UIinventory15On[58] = 1
            this._GenINFO[161] = -1
            this._GenINFO[162] = 0
            this._GenINFO[163] = round(len(CustomLists.UpgradeVault) - 6)
            this._GenINFO[166] = -1
            this._GenINFO[167] = -1
            this._GenINFO[159] = max(0, min(371, this._GenINFO[160]
              * (371 / (1 + this._GenINFO[163]))))
        if this._GenINFO[162] == 1:
            this._GenINFO[159] = max(0, min(371, getMouseY() - 57))
            this._GenINFO[160] = floor(min(this._GenINFO[163], this._GenINFO[159]
              / (371 / (1 + this._GenINFO[163]))))
        if this._GenINFO[166] != this._GenINFO[167]:
            this._GenINFO[167] = floor(this._GenINFO[166])
            if this._UIinventory15On[60] == 1:
                removeImage(this._UIinventory15[60])
                this._UIinventory15On[60] = 0
            if this._GenINFO[166] != -1:
                this._UIinventory15[60] = addImgInst("VaultHelp.png")
                attachImageToActor(this._UIinventory15[60], this.actor, 2, 123, 1)
                this._UIinventory15On[60] = 1
        if this._GenINFO[160] != this._GenINFO[161]:
            this._GenINFO[161] = floor(this._GenINFO[160])
            for index in range(6):
                if this._UIinventory15On[59][index] == 1:
                    removeImage(this._UIinventory15[59][index])
                if index + this._GenINFO[160] < Summoning("VaultUpgUNLOCKED", 0, 0):
                    this._UIinventory15[59][index] = addImgInst("VaultUpg"
                      + round(index + this._GenINFO[160])
                      + ".png")
                else:
                    this._UIinventory15[59][index] = addImgInst("Blank.png")
                GrowImgInstREAL(this._UIinventory15[59][index], 0, 0, 0, "OriginCentered")
                attachImageToActor(this._UIinventory15[59][index], this.actor, 168, round(61
                  + 66 * index), 1)
                this._UIinventory15On[59][index] = 1
    elif this._UIinventory15On[58] == 1:
        this._DN1 = 58
        if this._UIinventory15On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory15[floor(this._DN1)])
            this._UIinventory15On[floor(this._DN1)] = 0
        this._DN1 = 59
        for index2 in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][index2] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][index2])
                this._UIinventory15On[floor(this._DN1)][index2] = 0
        this._DN1 = 60
        if this._UIinventory15On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory15[floor(this._DN1)])
            this._UIinventory15On[floor(this._DN1)] = 0
        save.NONdummies[63] = this._GenINFO[160]
        save.OptionsListAccount[521] = this._GenINFO[160]
    if this._UIinventory15On[70][0] == 1:
        this._UIinventory15[70][0].set_rotation(15 * Trigg("sin", 0, 0.8))
    if save.MenuType2 == 75:
        if this._UIinventory15On[70][1] == 0:
            attachImageToActor(this._UIinventory15[70][1], this.actor, 238, 11, 1)
            this._UIinventory15On[70][1] = 1
            attachImageToActor(this._UIinventory15[70][2], this.actor, 520, 285, 1)
            this._UIinventory15On[70][2] = 1
            if this._GenINFO[223] == 0:
                this._UIinventory15[70][2].set_alpha(0)
    elif this._UIinventory15On[70][1] == 1:
        removeImage(this._UIinventory15[70][1])
        this._UIinventory15On[70][1] = 0
        removeImage(this._UIinventory15[70][2])
        this._UIinventory15On[70][2] = 0
    if save.MenuType2 == 74:
        if this._UIinventory15On[69][0] == 0:
            this._GenINFO[221] = 0
            this._GenINFO[250] = FirebaseStorage.getCompanionGuarantee(501)
            this._UIinventory15[69] = []
            this._UIinventory15On[69] = []
            this._UIinventory15[69].push(addImgInst("Event_Wish.png"))
            this._UIinventory15[69].push(addImgInst("Quest95.png"))
            for s in range(3):
                save.DummyText = "a"
                save.DummyText3 = "PetInTerritoryBattle"
                createRecycledActor(
                    getActorType(1), round(273
                      + 7 * floor((10 - s) / 10)
                      + (180 * s + -12 * floor((8 + s) / 10))), round(9
                      * floor((10 - s) / 10) + 6
                      * floor((9 + s) / 10) + 228), 0
                )
                getLastCreatedActor().enableActorDrawing()
                getLastCreatedActor().anchorToScreen()
                this._UIinventory15[69].push(getLastCreatedActor())
                this._DN1 = round(["34", "36", "35"][s])
                this._UIinventory15[69][round(2
                  + s)].setAnimation(str(CustomLists.CompanionDB[floor(this._DN1)][0]))
                r = this._UIinventory15[69]
                temp = round(2 + s)
                r[temp].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._DN1)][0])
                r = this._UIinventory15[69]
                temp = round(2 + s)
                o = save.MonsterDefinitionsGET
                o = o[this._UIinventory15[69][round(2
                  + s)].ActorEvents_1._MonsterType].DeathFrame
                r[temp].ActorEvents_1._DeathFrame = o
                r = this._UIinventory15[69]
                temp = round(2 + s)
                o = save.MonsterDefinitionsGET
                s = this._UIinventory15[69][round(2 + s)].ActorEvents_1._MonsterType
                r[temp].ActorEvents_1._MovingFrame = o[s].MovingFrame
                getLastCreatedActor().growTo(
                    2, 2, 0.3, Easing.quadOut
                )
            this._UIinventory15[69].push(addImgInst("Event_Wish2.png"))
            this._UIinventory15[69].push(addImgInst("Quest111.png"))
            this._UIinventory15On[69].push(0)
            this._UIinventory15On[69].push(0)
            this._UIinventory15On[69].push(0)
            this._UIinventory15On[69].push(0)
            this._UIinventory15On[69].push(0)
            this._UIinventory15On[69].push(0)
            this._UIinventory15On[69].push(0)
            attachImageToActor(this._UIinventory15[69][0], this.actor, 218, 45, 1)
            this._UIinventory15On[69][0] = 1
            GrowImgInstREAL(this._UIinventory15[69][1], 1, 1, 1, "OriginCentered")
            attachImageToActor(this._UIinventory15[69][1], this.actor, 632, 75, 1)
            this._UIinventory15On[69][1] = 1
            attachImageToActor(this._UIinventory15[69][5], this.actor, 742, 45, 1)
            this._UIinventory15On[69][5] = 1
            attachImageToActor(this._UIinventory15[69][6], this.actor, 812, 58, 1)
            GrowImgInstREAL(this._UIinventory15[69][6], 1, 1, 1, "OriginCentered")
            this._UIinventory15On[69][6] = 1
            this._UIinventory15[69][5].set_alpha(0)
            this._UIinventory15[69][6].set_alpha(0)
        this._UIinventory15[69][1].set_rotation(13 * Trigg("sin", 0, 0.9))
        this._UIinventory15[69][6].set_rotation(13 * Trigg("sin", -0.2, 0.9))
        if this._GenINFO[221] == 1.5:
            this._GenINFO[222] = 0
            this._DL2 = FirebaseStorage.getCompanionInfoMe()
            if null == this._DL2:
                this._DL2 = []
            if null == this._GenINFO[220]:
                this._GenINFO[220] = []
            if len(this._GenINFO[220]) != len(this._DL2):
                this._GenINFO[222] = str(this._DL2[round(len(this._DL2)
                  - 1)]).split(",")[0]
                this._GenINFO[221] = 2
            elif FirebaseStorage.getCompanionGuarantee(501) != this._GenINFO[250]:
                this._GenINFO[222] = 1
                this._GenINFO[221] = 2
        if this._GenINFO[251] == 1.5:
            this._GenINFO[252] = 0
            this._DL2 = FirebaseStorage.getCompanionInfoMe()
            if null == this._DL2:
                this._DL2 = []
            if null == this._GenINFO[220]:
                this._GenINFO[220] = []
            if len(this._GenINFO[220]) != len(this._DL2):
                this._GenINFO[252] = 1
                this._GenINFO[251] = 2
            elif FirebaseStorage.getCompanionGuarantee(501) != this._GenINFO[250]:
                this._GenINFO[252] = 0
                this._GenINFO[251] = 2
    elif this._UIinventory15On[69][0] == 1:
        this._DN1 = 69
        for index3 in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][index3] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][index3])
                this._UIinventory15On[floor(this._DN1)][index3] = 0
        recycleActor(this._UIinventory15[floor(this._DN1)][2])
        recycleActor(this._UIinventory15[floor(this._DN1)][3])
        recycleActor(this._UIinventory15[floor(this._DN1)][4])
    if save.MenuType2 == 71:
        if this._UIinventory15On[54] == 0:
            this._UIinventory15[54] = addImgInst("GrimoireBG.png")
            attachImageToActor(this._UIinventory15[54], this.actor, 138, 2, 1)
            this._UIinventory15On[54] = 1
            this._UIinventory15[57] = addImgInst("GrimoireStats.png")
            attachImageToActor(this._UIinventory15[57], this.actor, 2, 4, 1)
            this._UIinventory15On[57] = 1
            this._GenINFO[151] = -1
            this._GenINFO[152] = 0
            this._GenINFO[153] = round(len(CustomLists.GrimoireUpg) - 8)
            this._GenINFO[156] = -1
            this._GenINFO[157] = -1
        if this._GenINFO[152] == 1:
            this._GenINFO[149] = max(0, min(371, getMouseY() - 57))
            this._GenINFO[150] = floor(min(this._GenINFO[153], this._GenINFO[149]
              / (371 / (1 + this._GenINFO[153]))))
        if this._GenINFO[156] != this._GenINFO[157]:
            this._GenINFO[157] = floor(this._GenINFO[156])
            if this._UIinventory15On[56] == 1:
                removeImage(this._UIinventory15[56])
                this._UIinventory15On[56] = 0
            if this._GenINFO[156] != -1:
                this._UIinventory15[56] = addImgInst("GrimoireHelp.png")
                attachImageToActor(this._UIinventory15[56], this.actor, 2, 174, 1)
                this._UIinventory15On[56] = 1
        if this._GenINFO[150] != this._GenINFO[151]:
            this._GenINFO[151] = floor(this._GenINFO[150])
            for index4 in range(8):
                if this._UIinventory15On[55][index4] == 1:
                    removeImage(this._UIinventory15[55][index4])
                if index4 + this._GenINFO[150] < Summoning("GrimoireUpgUNLOCKED", 0, 0):
                    this._UIinventory15[55][index4] = addImgInst("GrimoireUpg"
                      + round(index4 + this._GenINFO[150])
                      + ".png")
                else:
                    this._UIinventory15[55][index4] = addImgInst("Blank.png")
                attachImageToActor(this._UIinventory15[55][index4], this.actor, 212, round(55
                  + 51 * index4), 1)
                this._UIinventory15On[55][index4] = 1
    elif this._UIinventory15On[54] == 1:
        this._DN1 = 54
        if this._UIinventory15On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory15[floor(this._DN1)])
            this._UIinventory15On[floor(this._DN1)] = 0
        this._DN1 = 55
        for index5 in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][index5] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][index5])
                this._UIinventory15On[floor(this._DN1)][index5] = 0
        this._DN1 = 56
        if this._UIinventory15On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory15[floor(this._DN1)])
            this._UIinventory15On[floor(this._DN1)] = 0
        this._DN1 = 57
        if this._UIinventory15On[floor(this._DN1)] == 1:
            removeImage(this._UIinventory15[floor(this._DN1)])
            this._UIinventory15On[floor(this._DN1)] = 0
    if save.MenuType2 == 67:
        if this._UIinventory15On[26] == 0:
            if "0" in str(save.OptionsListAccount[311]):
                save.OptionsListAccount[311] = StringTools.replace(str(save.OptionsListAccount[311]), "0", "")
            this._GenINFO[245] = 0
            this._GenINFO[246] = -1
            this._GenINFO[247] = -1
            this._GenINFO[248] = -1
            this._DN1 = 309
            this._DN2 = 64
            this._UIinventory15[26] = addImgInst("EventShop.png")
            attachImageToActor(this._UIinventory15[26], this.actor, floor(this._DN1), floor(this._DN2), 1)
            this._UIinventory15On[26] = 1
            if len(this._UIinventory15On[27]) < 4:
                this._DL1 = []
                this._DL2 = []
                this._DL1.push(addImgInst("EventShopBuy"
                  + this._GenINFO[38][round(4 * this._GenINFO[219])]
                  + ".png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("EventShopBuy"
                  + this._GenINFO[38][round(1 + 4 * this._GenINFO[219])]
                  + ".png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("EventShopBuy"
                  + this._GenINFO[38][round(2 + 4 * this._GenINFO[219])]
                  + ".png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("EventShopBuy"
                  + this._GenINFO[38][round(3 + 4 * this._GenINFO[219])]
                  + ".png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("EventBM.png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("EventBMb.png"))
                this._DL2.push(0)
                this._UIinventory15[27] = this._DL1
                this._UIinventory15On[27] = this._DL2
                GrowImgInstREAL(this._UIinventory15[27][0], 1, 1, 1, "OriginCentered")
                GrowImgInstREAL(this._UIinventory15[27][1], 1, 1, 1, "OriginCentered")
                GrowImgInstREAL(this._UIinventory15[27][2], 1, 1, 1, "OriginCentered")
                GrowImgInstREAL(this._UIinventory15[27][3], 1, 1, 1, "OriginCentered")
            for index6 in range(4):
                AdjustImgInst("width", this._UIinventory15[27][index6], 200)
                AdjustImgInst("height", this._UIinventory15[27][index6], 200)
                attachImageToActor(this._UIinventory15[27][index6], this.actor, round(this._DN1
                  + 32 + 274 * (index6 - 2 * floor(index6 / 2))), round(this._DN2
                  + 113 + 84 * floor(index6 / 2)), 1)
                this._UIinventory15On[27][index6] = 1
            attachImageToActor(this._UIinventory15[27][4], this.actor, round(this._DN1
              + 345), round(this._DN2 + 22), 1)
            this._UIinventory15On[27][4] = 1
            setOrderForImage(
                this._UIinventory15[27][4],
                getOrderForImage(this._UIinventory15[26])
            )
            attachImageToActor(this._UIinventory15[27][5], this.actor, round(this._DN1
              + 45), round(this._DN2 + 22), 1)
            this._UIinventory15On[27][5] = 1
            setOrderForImage(
                this._UIinventory15[27][5],
                getOrderForImage(this._UIinventory15[26])
            )
            this._UIinventory15[78] = addImgInst("EventCol.png")
            attachImageToActor(this._UIinventory15[78], this.actor, 18, 15, 1)
            this._UIinventory15[78].set_alpha(0)
            this._UIinventory15On[78] = 1
        this._DN1 = this._UIinventory15[78].get_x() / Engine.SCALE
        this._DN2 = this._GenINFO[248]
        for s in range(len(this._UIinventory15[79])):
            if this._UIinventory15On[79][s] == 1:
                this._UIinventory15[79][s].set_alpha(100
                  * this._UIinventory15[78].get_alpha()
                  / 100)
                this._UIinventory15[79][s].set_rotation(13
                  * Trigg("sin", s / -14, 0.75))
                this._DN3 = round(this._DN1 + 4 + 40 * (s - 7 * floor(s / 7)))
                  + 0 * Trigg("sin", 1.834 + s / 3.7, 1.15)
                this._DN4 = round(57 + 40 * floor(s / 7))
                  + 0 * Trigg("sin", 1.834 + s / 3.7, 1.15)
                setXForImage(this._UIinventory15[79][s], this._DN3)
                setYForImage(this._UIinventory15[79][s], this._DN4)
                if this._GenINFO[248] != s
                    and IsXYmouseWithinBounds(this._DN3, this._DN3 + 40, this._DN4, this._DN4 + 40) == 1:
                    GrowImgInstREAL(this._UIinventory15[79][s], 125, 125, 0.2, "Normal Out")
                    this._DN2 = s
                    this._GenINFO[246] = s
                elif this._GenINFO[248] == s
                    and IsXYmouseWithinBounds(this._DN3, this._DN3 + 40, this._DN4, this._DN4 + 40) == 0:
                    GrowImgInstREAL(this._UIinventory15[79][s], 100, 100, 0.2, "Normal Out")
        this._GenINFO[248] = this._DN2
        if this._GenINFO[246] != this._GenINFO[247]:
            this._GenINFO[247] = this._GenINFO[246]
            if this._UIinventory15On[80] == 1:
                removeImage(this._UIinventory15[80])
                this._UIinventory15On[80] = 0
            if this._GenINFO[246] >= 0:
                this._UIinventory15[80] = addImgInst("EventShopBuy"
                  + save.Number2Letter.indexOf(str(save.OptionsListAccount[311]).charAt(floor(this._GenINFO[246])))
                  + ".png")
                GrowImgInstREAL(this._UIinventory15[80], 1, 1, 1, "OriginCentered")
                AdjustImgInst("width", this._UIinventory15[80], 120)
                AdjustImgInst("height", this._UIinventory15[80], 120)
                attachImageToActor(
                    this._UIinventory15[80], this.actor,
                    round(this._UIinventory15[78].get_x() / Engine.SCALE + 24),
                    floor(385 + 3 * Trigg("sin", 0, 1.15)), 1
                )
                this._UIinventory15On[80] = 1
                GrowImgInstREAL(this._UIinventory15[80], 200, 200, 0.2, "Normal Out")
        if this._UIinventory15On[80] == 1:
            this._UIinventory15[80].set_alpha(100
              * this._UIinventory15[78].get_alpha()
              / 100)
            this._UIinventory15[80].set_rotation(16 * Trigg("sin", 0, 1))
            setYForImage(
                this._UIinventory15[80], 385 + 3
                * Trigg("sin", 0, 1.15)
            )
            setXForImage(
                this._UIinventory15[80],
                round(this._UIinventory15[78].get_x() / Engine.SCALE + 24)
            )
        for s in range(2):
            if this._UIinventory15On[27][round(4 + s)] == 1:
                if this._GenINFO[219] == round(1 + s)
                    and round(this._UIinventory15[27][round(4 + s)].get_y() / Engine.SCALE) == 24:
                    moveImageTo(this._UIinventory15[27][round(4
                      + s)], round(654 + -300
                      * s), 12, 0.3, Easing.expoOut)
                elif this._GenINFO[219] != round(1 + s)
                    and round(this._UIinventory15[27][round(4 + s)].get_y() / Engine.SCALE) == 11:
                    moveImageTo(this._UIinventory15[27][round(4
                      + s)], round(654 + -300
                      * s), 25, 0.3, Easing.expoOut)
    elif this._UIinventory15On[26] == 1:
        for index7 in range(5):
            this._DN1 = if index7 < 2 then 26 + index7 else 76 + index7
            if this._DN1 == 27 or this._DN1 == 79 or this._DN1 == 999:
                for index8 in range(len(this._UIinventory15On[floor(this._DN1)])):
                    if this._UIinventory15On[floor(this._DN1)][index8] == 1:
                        removeImage(this._UIinventory15[floor(this._DN1)][index8])
                        this._UIinventory15On[floor(this._DN1)][index8] = 0
            elif this._UIinventory15On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)])
                this._UIinventory15On[floor(this._DN1)] = 0
    if save.MenuType2 == 66:
        if this._UIinventory15On[21] == 0:
            if len(this._UIinventory15On[23]) < 9:
                this._DL1 = []
                this._DL2 = []
                this._DL1.push(addImgInst("VoteFill.png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("VoteFill.png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("VoteFill.png"))
                this._DL2.push(0)
                this._UIinventory15[23] = this._DL1
                this._UIinventory15On[23] = this._DL2
                this._DL1 = []
                this._DL2 = []
                this._DL1.push(addImgInst("VoteBon" + this._GenINFO[31][0] + ".png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("VoteBon" + this._GenINFO[31][1] + ".png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("VoteBon" + this._GenINFO[31][2] + ".png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("VoteBon" + this._GenINFO[31][3] + ".png"))
                this._DL2.push(0)
                this._UIinventory15[24] = this._DL1
                this._UIinventory15On[24] = this._DL2
                this._UIinventory15[21] = addImgInst("VoteBG.png")
                this._UIinventory15[22] = addImgInst("VoteMark.png")
                GrowImgInstREAL(this._UIinventory15[22], 1, 1, 1, "OriginCentered")
            attachImageToActor(this._UIinventory15[21], this.actor, 13, 16, 1)
            this._UIinventory15On[21] = 1
            e = 0
            while e < 3:
                s = [e++]
                attachImageToActor(this._UIinventory15[23][s[0]], this.actor, 423, round(173
                  + 61 * s[0]), 1)
                AdjustImgInst("width", this._UIinventory15[23][s[0]], -29400)
                this._UIinventory15On[23][s[0]] = 1
                runLater(1000 * (0.01 + 0.11 * s[0]), this.actor) with e = s:
                    if this._UIinventory15On[23][e[0]] == 1
                        and save.OptionsListAccount[308] != 0:
                        GrowImgInstREAL(this._UIinventory15[23][e[0]], -100
                          * round(294 * max(0, min(1, 1 - this._GenINFO[34][e[0]] / 100))), 100, 0.7, "Normal Out")
            e = 0
            while e < 4:
                s = e
                e += 1
                if s == 0:
                    attachImageToActor(this._UIinventory15[24][s], this.actor, 150, 81, 1)
                else:
                    attachImageToActor(this._UIinventory15[24][s], this.actor, 50, round(152
                      + 61 * (s - 1)), 1)
                GrowImgInstREAL(this._UIinventory15[24][s], 1, 1, 1, "OriginCentered")
                GrowImgInstREAL(this._UIinventory15[24][s], 1, 1, 1, "RepositionImgInst_Centered")
                AdjustImgInst("width", this._UIinventory15[24][s], 200)
                AdjustImgInst("height", this._UIinventory15[24][s], 200)
                this._UIinventory15On[24][s] = 1
            attachImageToActor(this._UIinventory15[22], this.actor, 449, 130, 1)
            this._UIinventory15[22].set_alpha(0)
            this._UIinventory15On[22] = 1
            if save.OptionsListAccount[308] == 0:
                this._GenINFO[32] = 0
                this._GenINFO[33] = -1
        if save.OptionsListAccount[309] != floor((save.TimeAway.GlobalTime + this._GenINFO[37]) / 604800)
            and save.OptionsListAccount[308] != 0:
            FirebaseStorage.startServerVarLoad()
            this._GenINFO[35] = 1
            save.OptionsListAccount[308] = 0
    elif this._UIinventory15On[21] == 1:
        for index9 in range(4):
            this._DN1 = 21 + index9
            if this._DN1 == 23 or this._DN1 == 24 or this._DN1 == 999:
                for index10 in range(len(this._UIinventory15On[floor(this._DN1)])):
                    if this._UIinventory15On[floor(this._DN1)][index10] == 1:
                        removeImage(this._UIinventory15[floor(this._DN1)][index10])
                        this._UIinventory15On[floor(this._DN1)][index10] = 0
            elif this._UIinventory15On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)])
                this._UIinventory15On[floor(this._DN1)] = 0
    if save.MenuType2 == 90:
        if this._UIinventory15On[73] == 0:
            if len(this._UIinventory15On[75]) < 9:
                this._DL1 = []
                this._DL2 = []
                this._DL1.push(addImgInst("VoteFillb.png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("VoteFillb.png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("VoteFillb.png"))
                this._DL2.push(0)
                this._UIinventory15[75] = this._DL1
                this._UIinventory15On[75] = this._DL2
                this._DL1 = []
                this._DL2 = []
                this._DL1.push(addImgInst("MeritBon" + this._GenINFO[233][0] + ".png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("MeritBon" + this._GenINFO[233][1] + ".png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("MeritBon" + this._GenINFO[233][2] + ".png"))
                this._DL2.push(0)
                this._DL1.push(addImgInst("MeritBon" + this._GenINFO[233][3] + ".png"))
                this._DL2.push(0)
                this._UIinventory15[76] = this._DL1
                this._UIinventory15On[76] = this._DL2
                this._UIinventory15[73] = addImgInst("VoteBGb.png")
                this._UIinventory15[74] = addImgInst("VoteMarkb.png")
                GrowImgInstREAL(this._UIinventory15[74], 1, 1, 1, "OriginCentered")
            attachImageToActor(this._UIinventory15[73], this.actor, 13, 16, 1)
            this._UIinventory15On[73] = 1
            e = 0
            while e < 3:
                s = [e++]
                attachImageToActor(this._UIinventory15[75][s[0]], this.actor, 477, round(173
                  + 61 * s[0]), 1)
                AdjustImgInst("width", this._UIinventory15[75][s[0]], -34800)
                this._UIinventory15On[75][s[0]] = 1
                runLater(1000 * (0.01 + 0.11 * s[0]), this.actor) with e = s:
                    if this._UIinventory15On[75][e[0]] == 1
                        and save.OptionsListAccount[450] != 0:
                        GrowImgInstREAL(this._UIinventory15[75][e[0]], -100
                          * round(348 * max(0, min(1, 1 - this._GenINFO[236][e[0]] / 100))), 100, 0.7, "Normal Out")
            e = 0
            while e < 4:
                s = e
                e += 1
                if s == 0:
                    attachImageToActor(this._UIinventory15[76][s], this.actor, 150, 81, 1)
                else:
                    attachImageToActor(this._UIinventory15[76][s], this.actor, 50, round(152
                      + 61 * (s - 1)), 1)
                GrowImgInstREAL(this._UIinventory15[76][s], 1, 1, 1, "OriginCentered")
                GrowImgInstREAL(this._UIinventory15[76][s], 1, 1, 1, "RepositionImgInst_Centered")
                AdjustImgInst("width", this._UIinventory15[76][s], 200)
                AdjustImgInst("height", this._UIinventory15[76][s], 200)
                this._UIinventory15On[76][s] = 1
            attachImageToActor(this._UIinventory15[74], this.actor, 507, 130, 1)
            this._UIinventory15[74].set_alpha(0)
            this._UIinventory15On[74] = 1
            if save.OptionsListAccount[450] == 0:
                this._GenINFO[234] = 0
                this._GenINFO[235] = -1
        if save.OptionsListAccount[451] != floor((save.TimeAway.GlobalTime + this._GenINFO[239]) / 604800)
            and save.OptionsListAccount[450] != 0:
            FirebaseStorage.startServerVarLoad()
            this._GenINFO[237] = 1
            save.OptionsListAccount[450] = 0
    elif this._UIinventory15On[73] == 1:
        for index11 in range(4):
            this._DN1 = 73 + index11
            if this._DN1 == 75 or this._DN1 == 76 or this._DN1 == 999:
                for index12 in range(len(this._UIinventory15On[floor(this._DN1)])):
                    if this._UIinventory15On[floor(this._DN1)][index12] == 1:
                        removeImage(this._UIinventory15[floor(this._DN1)][index12])
                        this._UIinventory15On[floor(this._DN1)][index12] = 0
            elif this._UIinventory15On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)])
                this._UIinventory15On[floor(this._DN1)] = 0
    if save.MenuType2 == 64:
        if this._GenINFO[8] == 1:
            this._GenINFO[9] -= 1
            if this._GenINFO[9] < 0:
                this._GenINFO[9] = this._GenINFO[10]
                this._GenINFO[10] = max(2, this._GenINFO[10] / 1.13)
                if this._GenINFO[10] < 2.1:
                    this._GenINFO[126] += 1
                e = 0
                while e < floor(this._GenINFO[0]):
                    s = e++
                    this._DN2 = 213 - 97 * min(2, this._GenINFO[0]
                      - 1 - 3 * floor(s / 3))
                      + 194 * (s - 3 * floor(s / 3))
                    this._DN3 = 144 - 59 * floor((this._GenINFO[0] - 1) / 3)
                      + 118 * floor(s / 3)
                    if IsXYmouseWithinBounds(this._DN2, this._DN2 + 191, this._DN3, this._DN3 + 116) == 1:
                        this._DN1 = 1
                        this._DRI2 = s
                        this._GenINFO[240] = 1
                        for index13 in range(floor(this._GenINFO[126])):
                            this._TRIGGEREDtext = "a" + this._DRI2
                            this._customEvent_OwlStuffz()
                        break
        if this._GenINFO[1] == 1:
            this._GenINFO[1] = 0
            if this._UIinventory15On[0] == 0:
                this._GenINFO[244] = 1
                runLater(50, this.actor):
                    this._GenINFO[244] = 0
                this._FeatherDisp = save.OptionsListAccount[253]
                this._UIinventory15[0] = addImgInst("OwlBG.png")
                if len(this._UIinventory15On[2]) < 9:
                    this._DL1 = []
                    this._DL2 = []
                    this._DL1.push(addImgInst("OwlUpg.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlUpg.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlUpg.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlUpg.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlUpg.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlUpg.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlUpg.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlUpg.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlUpg.png"))
                    this._DL2.push(0)
                    this._UIinventory15[2] = this._DL1
                    this._UIinventory15On[2] = this._DL2
                    this._UIinventory15[3] = addImgInst("OwlBub.png")
                    this._DL1 = []
                    this._DL2 = []
                    this._DL1.push(addImgInst("OwlSq.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlSq.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlSq.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlSq.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlSq.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlSq.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlSq.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlSq.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlSq.png"))
                    this._DL2.push(0)
                    this._DL1.push(addImgInst("OwlSq.png"))
                    this._DL2.push(0)
                    this._UIinventory15[4] = this._DL1
                    this._UIinventory15On[4] = this._DL2
                    this._UIinventory15[5] = addImgInst("OwlRec.png")
                    this._DL1 = []
                    this._DL2 = []
                    for index14 in range(10):
                        this._DL1.push(addImgInst("Feaz" + index14 + ".png"))
                        this._DL2.push(0)
                    this._UIinventory15[6] = this._DL1
                    this._UIinventory15[71] = addImgInst("OwlTree.png")
                if save.CurrentMap != 42:
                    save.DummyText3 = "Owl"
                    createRecycledActor(
                        getActorType(358), 635, 163, 0
                    )
                    getLastCreatedActor().growTo(
                        2, 2, 0, Easing.linear
                    )
                    getLastCreatedActor().anchorToScreen()
                    getLastCreatedActor().setAnimation("Owl")
                    this._GenINFO[231] = getLastCreatedActor()
            if save.CurrentMap != 42 and this._UIinventory15On[71] == 0:
                attachImageToActor(this._UIinventory15[71], this.actor, 590, 214, 1)
                this._UIinventory15On[71] = 1
            if this._UIinventory15On[0] == 0:
                attachImageToActor(this._UIinventory15[0], this.actor, 2, 5, 1)
                this._UIinventory15On[0] = 1
            if this._UIinventory15On[3] == 0:
                attachImageToActor(this._UIinventory15[3], this.actor, 674, 41, 1)
                this._UIinventory15On[3] = 1
            if this._UIinventory15On[1] == 0:
                attachImageToActor(this._UIinventory15[1], this.actor, 31, 392, 1)
                this._UIinventory15On[1] = 1
            this._DN1 = 2
            for s in range(9):
                if this._UIinventory15On[floor(this._DN1)][s] == 1:
                    removeImage(this._UIinventory15[floor(this._DN1)][s])
                    this._UIinventory15On[floor(this._DN1)][s] = 0
            for s in range(floor(this._GenINFO[0])):
                this._DN2 = 213 - 97 * min(2, this._GenINFO[0] - 1 - 3 * floor(s / 3))
                  + 194 * (s - 3 * floor(s / 3))
                this._DN3 = 144 - 59 * floor((this._GenINFO[0] - 1) / 3)
                  + 118 * floor(s / 3)
                attachImageToActor(this._UIinventory15[2][s], this.actor, floor(this._DN2), floor(this._DN3), 1)
                this._UIinventory15On[2][s] = 1
            for s in range(floor(min(10, save.OptionsListAccount[262]))):
                if this._UIinventory15On[4][s] == 0:
                    this._DN2 = 618 + 67 * (s - 5 * floor(s / 5))
                    if save.OptionsListAccount[262] < 5:
                        this._DN3 = 344
                    else:
                        this._DN3 = 271 + 73 * floor(s / 5)
                    attachImageToActor(this._UIinventory15[4][s], this.actor, floor(this._DN2), floor(this._DN3), 1)
                    this._UIinventory15On[4][s] = 1
                    GrowImgInstREAL(this._UIinventory15[6][s], 0, 0, 0, "OriginCentered")
                    attachImageToActor(this._UIinventory15[6][s], this.actor, floor(this._DN2), floor(this._DN3), 1)
                    this._UIinventory15On[6][s] = 1
                if s == 0 and this._UIinventory15On[5] == 0:
                    attachImageToActor(this._UIinventory15[5], this.actor, 616, 409, 1)
                    this._UIinventory15On[5] = 1
    elif this._UIinventory15On[0] == 1:
        if save.CurrentMap != 42:
            recycleActor(this._GenINFO[231])
            this._GenINFO[231] = 0
        if this._UIinventory15On[71] == 1:
            removeImage(this._UIinventory15[71])
            this._UIinventory15On[71] = 0
        for index15 in range(7):
            this._DN1 = index15
            if this._DN1 == 2 or this._DN1 == 4 or this._DN1 == 6:
                for index16 in range(len(this._UIinventory15On[floor(this._DN1)])):
                    if this._UIinventory15On[floor(this._DN1)][index16] == 1:
                        removeImage(this._UIinventory15[floor(this._DN1)][index16])
                        this._UIinventory15On[floor(this._DN1)][index16] = 0
            elif this._UIinventory15On[floor(this._DN1)] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)])
                this._UIinventory15On[floor(this._DN1)] = 0
```

**Uses:** `AdjustImgInst`, `DialogueETC`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `PlaySound`, `Summoning`, `Trigg`, `_customEvent_OwlStuffz`, `addImgInst`, `anchorToScreen`, `charAt`, `enableActorDrawing`, `get_alpha`, `get_x`, `get_y`, `growTo`, `indexOf`, `push`, `setAnimation`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `DummyNumber`, `DummyText`, `DummyText2`, `DummyText3`, `Lv0`, `MenuType2`, `MonsterDefinitionsGET`, `NONdummies`, `Number2Letter`, `OptionsListAccount`, `TimeAway`, `UpgVault`  

### _event_5

**Inputs:** `graphics`, `i`, `s`

**Tables:** `CompanionDB[*][7]`, `NinjaInfo[38][*]`, `NinjaInfo[39]`, `NinjaInfo[39][*]`

```python
Number2Letter_entry = str(save.Number2Letter[floor(this._GenINFO[38][floor(this._DRI)])])
if this.wrapper.enabled:
    if save.MenuType2 == 70:
        graphics.setFont(getFont(675))
        this._DN1 = this._UIinventory15[53][2].get_x() / Engine.SCALE
        this._DN2 = this._UIinventory15[53][2].get_y() / Engine.SCALE
        if this._GenINFO[213] == 1
            and this._GenINFO[212][50] >= 1
            and this._GenINFO[212][50] != 3:
            this._DN3 = 0
            this._DN4 = 1
            for index in range(25):
                if this._GenINFO[212][round(25 + index)] == 1:
                    if this._GenINFO[212][index] == 6:
                        this._DN4 *= 5
                    elif this._GenINFO[212][index] == 7:
                        this._DN4 *= 1.5
                    elif this._GenINFO[212][index] == 9:
                        this._DN4 *= 2
                    elif this._GenINFO[212][index] != 8:
                        this._DN3 = if this._GenINFO[212][round(max(0, index + -1))] == 8 then this._DN3
                          + 5 * "5 15 25 50 150 5555".split(" ")[floor(this._GenINFO[212][index])] else this._DN3
                          + "5 15 25 50 150 5555".split(" ")[floor(this._GenINFO[212][index])]
            graphics.setFont(getFont(223))
            this._DT1 = "Total_PTS:"
            graphics.drawString(
                this._DT1,
                round(this._DN1 + 129 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + 89)
            )
            this._DT1 = str(CommaNotation(ceil(this._DN3 * this._DN4)))
            graphics.drawString(
                this._DT1,
                round(this._DN1 + 129 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + 106)
            )
            this._GenINFO[214] = ceil(this._DN3 * this._DN4)
            graphics.setFont(getFont(707))
            if this._GenINFO[218] == 0:
                graphics.drawString("r", 655, 83)
        elif this._GenINFO[213] == 2 and this._GenINFO[225] >= 0.5:
            if this._GenINFO[225] >= 0.5:
                graphics.setFont(getFont(223))
                this._DT1 = "Gold"
                graphics.drawString(
                    this._DT1,
                    round(677 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 90
                )
                this._DT1 = str(round(this._GenINFO[227]))
                graphics.drawString(
                    this._DT1,
                    round(677 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 106
                )
                graphics.setFont(getFont(315))
                this._DT1 = "Lives_Left:"
                graphics.drawString(
                    this._DT1,
                    round(766 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 90
                )
                this._DT1 = ""
                i = 0
                while i < round(this._GenINFO[226]):
                    i += 1
                    this._DT1 += "滞@"
                i = 0
                while i < round(3 - this._GenINFO[226]):
                    i += 1
                    this._DT1 += "滝@"
                graphics.drawString(
                    this._DT1,
                    round(766 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 106
                )
        elif not (this._GenINFO[213] == 3 and this._GenINFO[255] >= 1):
            this._DT1 = "耳"
            if isMouseDown()
                and IsXYmouseWithinBounds(this._DN1 + 82, this._DN1 + 82 + 97, this._DN2 + 90, this._DN2 + 90 + 40) == 1
                or "Blank" not in save.InventoryOrder
                or this._GenINFO[147] == 1
                or save.OptionsListAccount[325] == 0:
                this._DT1 = "而"
            graphics.drawString(this._DT1, round(this._DN1 + 82), round(this._DN2 + 90))
            graphics.setFont(getFont(315))
            if "Blank" not in save.InventoryOrder:
                graphics.drawString(
                    "FULL_INVENTORY",
                    round(this._DN1 + 129 - graphics.font.getTextWidth("FULL_INVENTORY")
                      / Engine.SCALE / 2), round(this._DN2
                      + 82)
                )
        if this._GenINFO[213] == 2:
            if round(this._GenINFO[227]) > 0:
                graphics.setFont(getFont(223))
                this._DL1 = "655 409 680 409 655 390 680 390 655 364 680 364 655 349 680 349 668 335 655 312 680 312 655 299 680 299 655 286 680 286 655 263 680 263 655 250 680 250 668 236 655 209 680 209 655 189 680 189 655 158 680 158 668 141".split(" ")
                for index2 in range(27):
                    if round(this._GenINFO[227]) > index2:
                        graphics.drawString("答", this._DL1[round(2
                          * index2)], this._DL1[round(2
                          * index2 + 1)])
            elif this._GenINFO[225] == 0:
                graphics.setFont(getFont(101))
                graphics.drawString(
                    "I",
                    round(422 - graphics.font.getTextWidth("I") / Engine.SCALE / 2),
                    round(this._UIinventory15[53][0].get_y() / Engine.SCALE - 80)
                )
                graphics.setFont(getFont(109))
                this._DT1 = "You_have_" + round(save.OptionsListAccount[325])
                  + "_plays_left"
                graphics.alpha = (85 + 15 * Trigg("sin", 1, 2)) / 100
                graphics.drawString(
                    this._DT1,
                    round(419 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2),
                    round(this._UIinventory15[53][0].get_y() / Engine.SCALE + 42)
                )
                graphics.alpha = 1
        if this._GenINFO[213] == 4:
            if round(len(this._GenINFO[271])) > 0:
                for index3 in range(52):
                    if index3 not in this._GenINFO[271]:
                        graphics.setFont(fontorealz("PokerCardSuits", round(index3
                          - 4 * floor(index3 / 4))))
                        graphics.drawString(str("23456789TJQKA".split("")[floor(index3
                          / 4)]), round(236 + 15
                          * (index3 - 26 * floor(index3 / 26))), round(78
                          + 20 * floor(index3 / 26)))
                graphics.setFont(getFont(472))
                this._DT1 = "Cards_Dealt:temp" + len(this._GenINFO[271])
                graphics.drawString(
                    this._DT1,
                    round(425 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2),
                    round(this._UIinventory15[53][0].get_y() / Engine.SCALE + 185)
                )
                graphics.setFont(getFont(734))
                if this._GenINFO[226] == 1:
                    graphics.alpha = (85 + 15 * Trigg("sin", 0, 1.6)) / 100
                    graphics.drawString("y", 519, 124)
                    graphics.alpha = 1
                this._DN1 = -1
                if len(this._GenINFO[271]) >= "3":
                    this._DN1 = 0
                if len(this._GenINFO[271]) >= "8":
                    this._DN1 = 1
                if len(this._GenINFO[271]) >= "13":
                    this._DN1 = 2
                if len(this._GenINFO[271]) >= "20":
                    this._DN1 = 3
                if len(this._GenINFO[271]) >= "28":
                    this._DN1 = 4
                if this._DN1 >= 0:
                    graphics.drawString("x", 654, round(385 - 50 * this._DN1))
                this._DN1 = this._UIinventory15[53][2].get_x() / Engine.SCALE
                if this._GenINFO[255] == 1:
                    graphics.setFont(getFont(734))
                    this._DT1 = "焰"
                    graphics.drawString(
                        this._DT1,
                        round(419 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2),
                        round(this._UIinventory15[53][0].get_y() / Engine.SCALE + 106)
                    )
                    this._DT1 = "纳"
                    if isMouseDown() and IsXYmouseWithinBounds(258, 411, 350, 420) == 1:
                        this._DT1 = "纤"
                        if floor(this._GenINFO[271][round(round(len(this._GenINFO[271]) - 1))] / 4) == 12:
                            graphics.drawString(
                                ".", 320,
                                round(this._UIinventory15[53][0].get_y()
                                  / Engine.SCALE + 175)
                            )
                    graphics.drawString(
                        this._DT1, 270,
                        round(this._UIinventory15[53][0].get_y() / Engine.SCALE + 128)
                    )
                    this._DT1 = "级"
                    if isMouseDown() and IsXYmouseWithinBounds(428, 568, 350, 420) == 1:
                        this._DT1 = "纂"
                        if floor(this._GenINFO[271][round(round(len(this._GenINFO[271]) - 1))] / 4) == 0:
                            graphics.drawString(
                                ".", 495,
                                round(this._UIinventory15[53][0].get_y()
                                  / Engine.SCALE + 175)
                            )
                    graphics.drawString(
                        this._DT1, 445,
                        round(this._UIinventory15[53][0].get_y() / Engine.SCALE + 128)
                    )
                graphics.setFont(getFont(707))
                if this._GenINFO[218] == 0 and this._GenINFO[255] == 1:
                    graphics.drawString("r", 655, 83)
            else:
                graphics.setFont(getFont(101))
                graphics.drawString(
                    "z",
                    round(389 - graphics.font.getTextWidth("I") / Engine.SCALE / 2),
                    round(this._UIinventory15[53][0].get_y() / Engine.SCALE - 80)
                )
                graphics.setFont(getFont(109))
                this._DT1 = "You_have_" + round(save.OptionsListAccount[325])
                  + "_plays_left"
                graphics.alpha = (85 + 15 * Trigg("sin", 1, 2)) / 100
                graphics.drawString(
                    this._DT1,
                    round(419 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2),
                    round(this._UIinventory15[53][0].get_y() / Engine.SCALE + 42)
                )
                graphics.alpha = 1
        if save.OptionsListAccount[344] > -1:
            graphics.setFont(getFont(475))
            this._DT1 = "Jackpot_Guaranteed_in_"
              + save.OptionsListAccount[344]
              + "_plays!"
            if save.OptionsListAccount[344] == 0:
                if Thingies("CanExitEventMinigame", this._GenINFO[213], 0) == 0:
                    this._DT1 = "Jackpot_Guaranteed_RIGHT_NOW!"
                else:
                    this._DT1 = "__"
            graphics.alpha = round(84 + 16 * Trigg("sin", 0, 1.2)) / 100
            graphics.drawString(
                this._DT1,
                round(this._DN1 + 129 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(this._DN2
                  + 437)
            )
            graphics.alpha = 1
        graphics.setFont(getFont(223))
        graphics.alpha = 0.8
        graphics.drawString("者", round(this._DN1 + 225), round(this._DN2 + 46))
        this._DT1 = str(round(save.OptionsListAccount[310]))
        graphics.drawString(
            this._DT1,
            round(this._DN1 + 224 - graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE), round(this._DN2
              + 48)
        )
        graphics.alpha = 1
        if Thingies("CanExitEventMinigame", this._GenINFO[213], 0) == 1
            and save.OptionsListAccount[325] > 1:
            graphics.setFont(getFont(324))
            graphics.drawString(
                str(save.OptionsListAccount[325]),
                round(this._DN1 + (200 - graphics.font.getTextWidth(str(save.OptionsListAccount[325]))
                  / Engine.SCALE / 2)), round(this._DN2
                  + 96)
            )
            graphics.drawString("LEFT", round(this._DN1 + 184), round(this._DN2 + 110))
        if isMouseDown() and IsXYmouseWithinBounds(38, 194, 99, 139) == 1:
            this._DT1 = str(this._GenINFO[242])
            for index4 in range(6):
                graphics.setFont(getFont(628))
                graphics.drawString("QRRRS", 870, 144 + 50 * index4)
                graphics.setFont(getFont(109))
                graphics.drawString(str(this._DT1.split(",")[index4]), 880, 152
                  + 50 * index4)
        this._DN1 = this._UIinventory15[53][4].get_x() / Engine.SCALE
        this._DN2 = this._UIinventory15[53][4].get_y() / Engine.SCALE
        graphics.setFont(getFont(109))
        if save.OptionsListAccount[29] < 50:
            this._DT1 = "Collect_" + round(50 - save.OptionsListAccount[29])
              + "_more_" + RunCodeOfType("Event_BoxDropNAME")
            this._DT2 = "for_a_free_play"
        else:
            this._DT1 = "Here's_your_Free_Play,"
            this._DT2 = "come_back_tomorrow!"
        graphics.drawString(this._DT1, round(this._DN1 + 11), round(this._DN2 + 39))
        graphics.drawString(this._DT2, round(this._DN1 + 11), round(this._DN2 + 55))
        if this._UIinventory15[53][4].get_y() / Engine.SCALE > -12
            and save.OptionsListAccount[325] == 0:
            graphics.setFont(getFont(591))
            graphics.drawString("蚊", 5, 136)
            graphics.alpha = 0.8
            if save.OptionsListAccount[326] == 1:
                this._DT1 = "Come_Back_Tomorrow!"
            else:
                this._DT1 = "Buy_Extra_Plays"
            graphics.drawString(
                this._DT1,
                round(113 - round(graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), 153
            )
            graphics.alpha = 1
            this._DT1 = "600,1200,1800,3500"
            if this._GenINFO[148] >= 0:
                graphics.drawString("Cost:temp"
                  + this._DT1.split(",")[floor(this._GenINFO[148])]
                  + "虔", 25, 243)
            elif save.OptionsListAccount[326] == 1:
                graphics.drawString("Wait_'till_Tomorrow", 23, 243)
            else:
                graphics.drawString("Select_Amount", 23, 243)
            if this._GenINFO[148] >= 0:
                graphics.drawString("蚀", 4 + 48 * this._GenINFO[148], 157)
            graphics.drawString("虫", 16, 166)
            graphics.drawString("虚", 158, 236)
        if this._GenINFO[243] == 1:
            graphics.setFont(getFont(726))
            graphics.drawString("멋", 3, 428)
            graphics.setFont(getFont(109))
            if save.OptionsListAccount[485] < 600:
                save.OptionsListAccount[485] = 600
            if save.OptionsListAccount[484] < 25:
                this._DT1 = TimerDisplay(max(0, Thingies("EventTimeToNextFreeClaimio", 0, 0)
                  - save.OptionsListAccount[485]))
                  + "엌"
            else:
                this._DT1 = "6_trillion_years엌"
            graphics.drawString(this._DT1, 40, 453)
        if this._GenINFO[259] == 1
            and this._UIinventory15[53][4].get_y() / Engine.SCALE > -12:
            this._GenINFO[260].enableActorDrawing()
            this._UIinventory15[82].set_alpha(1)
            this._Fonto = getFont(223)
            graphics.setFont(this._Fonto)
            this._DT1 = "Tradeable_Pet"
            graphics.drawString(
                this._DT1,
                round(148 - round(graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), 290
            )
            graphics.setFont(getFont(472))
            this._DT1 = str(RunCodeOfType("Event_BigPetName"))
            graphics.drawString(
                this._DT1,
                round(148 - round(graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), 304
            )
            graphics.setFont(getFont(753))
            this._DT1 = "*temp" + CustomLists.CompanionDB[floor(this._GenINFO[262])][7]
            graphics.drawString(
                this._DT1,
                round(148 - round(graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), 322
            )
            if this._GenINFO[261] == 0:
                graphics.setFont(getFont(109))
                this._DT1 = "貴Odds貯"
                graphics.drawString(
                    this._DT1,
                    round(64 - round(graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), 357
                )
                this._DT1 = "1_in_" + round(10
                  * (100 - min(99, max(0, FirebaseStorage.getCompanionGuarantee(601))
                  / 2))) / 10
                graphics.drawString(
                    this._DT1,
                    round(64 - round(graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), 371
                )
                this._DN1 = round(60 - max(0, FirebaseStorage.getCompanionGuarantee(601)))
                if this._DN1 > 0:
                    graphics.setFont(this._Fonto)
                    this._DT1 = "Guarantee_in"
                    graphics.drawString(
                        this._DT1,
                        round(64 - round(graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)), 390
                    )
                    this._DT1 = this._DN1 + "_tries"
                else:
                    graphics.setFont(this._Fonto)
                    this._DT1 = "Guaranteed"
                    graphics.drawString(
                        this._DT1,
                        round(64 - round(graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)), 390
                    )
                    this._DT1 = "RIGHT_NOW!"
                graphics.drawString(
                    this._DT1,
                    round(64 - round(graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), 403
                )
                if this._GenINFO[264] == 0.5:
                    graphics.setFont(getFont(591))
                    this._DT1 = "Waiting"
                    graphics.drawString(
                        this._DT1,
                        round(157 - round(graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)), 364
                    )
                    this._DT1 = "for"
                    graphics.drawString(
                        this._DT1,
                        round(157 - round(graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)), 377
                    )
                    this._DT1 = "server"
                    i = 0
                    while i < floor(3.5 * abs(Trigg("sin", 0, 1))):
                        i += 1
                        this._DT1 += "."
                    graphics.drawString(
                        this._DT1,
                        round(157 - round(graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)), 390
                    )
                elif this._GenINFO[264] == 2:
                    graphics.setFont(getFont(222))
                    graphics.drawString("R", 117, 364)
                elif this._GenINFO[264] == 3:
                    graphics.setFont(getFont(222))
                    graphics.drawString("S", 117, 364)
                else:
                    graphics.setFont(getFont(591))
                    this._DT1 = FirebaseStorage.getMyStars()
                      + ("/" + this._GenINFO[263] + "앨")
                    graphics.drawString(
                        this._DT1,
                        round(157 - round(graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)), 364
                    )
                    if IsXYmouseWithinBounds(122, 190, 374, 409) == 1
                        and isMouseDown()
                        or FirebaseStorage.getMyStars() < this._GenINFO[263]:
                        graphics.drawString(
                            "셀",
                            round(157 - round(graphics.font.getTextWidth("앰")
                              / Engine.SCALE / 2)), 381
                        )
                    else:
                        graphics.drawString(
                            "앰",
                            round(157 - round(graphics.font.getTextWidth("앰")
                              / Engine.SCALE / 2)), 381
                        )
    if save.MenuType2 == 75:
        graphics.setFont(getFont(336))
        graphics.drawString(
            "RANK_"
            + max(0, FirebaseStorage.getAprilFoolsRank()), 403, 117
        )
        graphics.drawString(
            str(round(max(200 - 20 * FirebaseStorage.getAprilFoolsRank(), max(20 - FirebaseStorage.getAprilFoolsRank(), 1)))), 362, 225
        )
        if FirebaseStorage.getAprilFoolsTimer() < 1:
            graphics.drawString("NOW!!!", 488, 254)
        else:
            graphics.drawString(
                str(FirebaseStorage.getAprilFoolsTimer()), 488, 254
            )
    if save.MenuType2 == 67:
        this._DN1 = this._UIinventory15[26].get_x() / Engine.SCALE + 2
        this._DN2 = this._UIinventory15[26].get_y() / Engine.SCALE
        graphics.setFont(getFont(109))
        if "On" == str(eventStatus()):
            this._DT1 = str(RunCodeOfType("Event_InProgSentence"))
            this._DT2 = "each_day_for_a_free_play!_Unspent_Event_Points_stay_for_next_event!"
        else:
            this._DT1 = str(RunCodeOfType("Event_EndedSentence"))
            this._DT2 = "New_event_coming_real_soon!"
        graphics.drawString(
            this._DT1,
            round(this._DN1 + (244 - round(graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE / 2))), round(this._DN2
              + 265)
        )
        graphics.drawString(
            this._DT2,
            round(this._DN1 + (244 - round(graphics.font.getTextWidth(this._DT2)
              / Engine.SCALE / 2))), round(this._DN2
              + 284)
        )
        graphics.setFont(getFont(726))
        this._DT1 = if this._GenINFO[245] == 0 then "阀" else "闻"
        graphics.drawString(
            this._DT1,
            round(this._DN1 + 355 - round(graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE)), round(this._DN2
              + 305)
        )
        graphics.setFont(getFont(336))
        this._DT1 = str(CommaNotation(save.OptionsListAccount[310]))
        graphics.drawString(
            this._DT1,
            round(this._DN1 + 506 - round(graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE)), round(this._DN2
              + 53)
        )
        for s in range(4):
            this._DRI = round(s + 4 * this._GenINFO[219])
            this._DRI2 = s
            graphics.setFont(getFont(109))
            this._DT1 = str(CustomLists.NinjaInfo[39][round(2
              * this._GenINFO[38][floor(this._DRI)])])
            if Number2Letter_entry in str(save.OptionsListAccount[311]):
                this._DT1 += "temp@_You_own_this_upgrade_~)"
            else:
                this._DT1 += "temp@_Cost:"
                  + CustomLists.NinjaInfo[39][round(1
                  + 2 * this._GenINFO[38][floor(this._DRI)])]
            this._DL1 = []
            this._DL1.push(178)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for index5 in range(len(this._DL2)):
                if index5 == 0:
                    graphics.setFont(getFont(472))
                elif index5 + 1 == len(this._DL2):
                    if Number2Letter_entry in str(save.OptionsListAccount[311]):
                        graphics.setFont(getFont(137))
                    else:
                        graphics.setFont(getFont(223))
                else:
                    graphics.setFont(getFont(109))
                graphics.drawString(
                    str(this._DL2[index5]),
                    round(round(this._DN1 + 188
                      + 274 * (this._DRI2 - 2 * floor(this._DRI2 / 2)))
                      - round(graphics.font.getTextWidth(str(this._DL2[index5]))
                      / Engine.SCALE / 2)), round(round(this._DN2
                      + 125 + 84 * floor(this._DRI2 / 2))
                      + (-3 * floor((9 - index5) / 9)
                      - 8 * (len(this._DL2) - 1)
                      + 17 * index5))
                )
            if this._UIinventory15On[27][s] == 1:
                this._UIinventory15[27][s].set_rotation(16 * Trigg("sin", s / -10, 1))
                setYForImage(
                    this._UIinventory15[27][s], round(this._DN2
                      + 113 + 84 * floor(s / 2))
                      + 2
                    * Trigg("sin", 1.834 + s / 3.7, 1.15)
                )
            if this._GenINFO[39] == this._DRI
                and (graphics.setFont(getFont(251)), graphics.drawString("}", round(round(this._DN1 + 8 + 274 * (this._DRI2 - 2 * floor(this._DRI2 / 2)))), round(round(this._DN2 + 89 + 84 * floor(this._DRI2 / 2)))), Number2Letter_entry in str(save.OptionsListAccount[311]) or save.OptionsListAccount[310] < CustomLists.NinjaInfo[39][round(1 + 2 * this._GenINFO[38][floor(this._DRI)])]):
                graphics.setFont(getFont(222))
                graphics.drawString("y", round(round(this._DN1
                  + 475)), round(round(this._DN2
                  + 259 + 1)))
        if this._GenINFO[39] == -1:
            graphics.setFont(getFont(222))
            graphics.drawString("y", round(round(this._DN1
              + 475)), round(round(this._DN2
              + 259 + 1)))
        this._DN1 = 0
        if str(save.Number2Letter[floor(this._GenINFO[38][0])]) in str(save.OptionsListAccount[311]):
            this._DN1 = round(this._DN1 + 1)
        if str(save.Number2Letter[floor(this._GenINFO[38][1])]) in str(save.OptionsListAccount[311]):
            this._DN1 = round(this._DN1 + 1)
        if str(save.Number2Letter[floor(this._GenINFO[38][2])]) in str(save.OptionsListAccount[311]):
            this._DN1 = round(this._DN1 + 1)
        if str(save.Number2Letter[floor(this._GenINFO[38][3])]) in str(save.OptionsListAccount[311]):
            this._DN1 = round(this._DN1 + 1)
        if this._UIinventory15[27][4].get_y() / Engine.SCALE > 82 and this._DN1 == 4:
            moveImageTo(this._UIinventory15[27][4], 654, 25, 1, Easing.quadOut)
        this._DN1 = 0
        if str(save.Number2Letter[floor(this._GenINFO[38][4])]) in str(save.OptionsListAccount[311]):
            this._DN1 = round(this._DN1 + 1)
        if str(save.Number2Letter[floor(this._GenINFO[38][5])]) in str(save.OptionsListAccount[311]):
            this._DN1 = round(this._DN1 + 1)
        if str(save.Number2Letter[floor(this._GenINFO[38][6])]) in str(save.OptionsListAccount[311]):
            this._DN1 = round(this._DN1 + 1)
        if str(save.Number2Letter[floor(this._GenINFO[38][7])]) in str(save.OptionsListAccount[311]):
            this._DN1 = round(this._DN1 + 1)
        if this._UIinventory15[27][5].get_y() / Engine.SCALE > 82 and this._DN1 == 4:
            moveImageTo(this._UIinventory15[27][5], 354, 25, 1, Easing.quadOut)
        graphics.alpha = 100 * this._UIinventory15[78].get_alpha() / 100
        if this._GenINFO[246] < 0:
            graphics.setFont(getFont(472))
            this._DT1 = "Event_Collection:temp"
              + len(str(save.OptionsListAccount[311]))
              + "/" + round(len(CustomLists.NinjaInfo[39]) / 2)
            graphics.drawString(
                this._DT1,
                round(
                    this._UIinventory15[78].get_x() / Engine.SCALE + 145
                    - round(graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2)
                ), 383
            )
            graphics.setFont(getFont(109))
            this._DT1 = "Select_an_Event_Bonus_from_your"
            graphics.drawString(
                this._DT1,
                round(
                    this._UIinventory15[78].get_x() / Engine.SCALE + 145
                    - round(graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2)
                ), 406
            )
            this._DT1 = "collection_to_see_what_it_does!"
            graphics.drawString(
                this._DT1,
                round(
                    this._UIinventory15[78].get_x() / Engine.SCALE + 145
                    - round(graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2)
                ), 424
            )
        else:
            this._DRI = save.Number2Letter.indexOf(str(save.OptionsListAccount[311]).charAt(floor(this._GenINFO[246])))
            this._DT1 = str(CustomLists.NinjaInfo[39][round(2 * this._DRI)])
            this._DL1 = []
            this._DL1.push(178)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            i = 0
            while i < len(this._DL2):
                s = i
                i += 1
                if s == 0:
                    graphics.setFont(getFont(472))
                else:
                    graphics.setFont(getFont(109))
                graphics.drawString(
                    str(this._DL2[s]),
                    round(round(this._UIinventory15[78].get_x()
                      / Engine.SCALE + 183) - round(graphics.font.getTextWidth(str(this._DL2[s]))
                      / Engine.SCALE / 2)), round(-3
                      * floor((9 - s) / 9) - 8
                      * (len(this._DL2) - 1) + 17
                      * s + 401)
                )
        graphics.alpha = 1
    if save.MenuType2 == 74:
        this._UIinventory15[69][5].set_alpha(0)
        this._UIinventory15[69][6].set_alpha(0)
        if this._GenINFO[221] == 2:
            if this._GenINFO[222] >= 24:
                if this._GenINFO[222] == 28:
                    graphics.setFont(getFont(475))
                    graphics.drawString(
                        "YOU_GOT_A",
                        round(662 - round(graphics.font.getTextWidth("YOU_GOT_A")
                          / Engine.SCALE / 2)), 106
                    )
                    graphics.drawString(
                        "RIPTIDE!!!",
                        round(662 - round(graphics.font.getTextWidth("RIPTIDE!!!")
                          / Engine.SCALE / 2)), 122
                    )
                else:
                    graphics.setFont(getFont(223))
                    graphics.drawString(
                        "YOU_GOT_AN",
                        round(662 - round(graphics.font.getTextWidth("YOU_GOT_AN")
                          / Engine.SCALE / 2)), 106
                    )
                    graphics.drawString(
                        "EXCLUSIVE!",
                        round(662 - round(graphics.font.getTextWidth("EXCLUSIVE!")
                          / Engine.SCALE / 2)), 122
                    )
            else:
                graphics.setFont(getFont(315))
                graphics.drawString(
                    "Sorry,_not_today...",
                    round(662 - round(graphics.font.getTextWidth("Sorry,_not_today...")
                      / Engine.SCALE / 2)), 114
                )
            this._DT1 = "(Click_to_Confirm)"
        elif this._GenINFO[221] == 1:
            this._DT1 = "Good_luck..."
        else:
            GlobalTime_value = FirebaseStorage.getFreeCompanionRemainingTimeDaily(
                1000
                * save.TimeAway.GlobalTime
            )
            if GlobalTime_value <= 0:
                this._DT1 = "Click_Here_to_WISH!"
                this._UIinventory15[69][1].set_alpha(1)
                if len(FirebaseStorage.getCompanionInfoMe()) >= max(120, FirebaseStorage.getStorage()):
                    this._DT1 = "Pet_Storage_Full"
                    graphics.setFont(getFont(223))
                    graphics.drawString(
                        "Go_trash_some_pets",
                        round(662 - round(graphics.font.getTextWidth("Go_trash_some_pets")
                          / Engine.SCALE / 2)), 106
                    )
                    graphics.drawString(
                        "to_make_room!",
                        round(662 - round(graphics.font.getTextWidth("to_make_room!")
                          / Engine.SCALE / 2)), 122
                    )
                    this._UIinventory15[69][1].set_alpha(0.2)
            if GlobalTime_value > 0
                or FirebaseStorage.getCompanionGuarantee(501) == 80
                or this._GenINFO[251] > 0
                and FirebaseStorage.getCompanionGuarantee(501) == 81:
                if this._GenINFO[250] < 81:
                    graphics.setFont(getFont(137))
                    this._DT1 = "Crystals_Owned:"
                      + round(max(0, FirebaseStorage.getMyStars()))
                    graphics.drawString(
                        this._DT1,
                        round(905 - round(graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE)), 359
                    )
                    graphics.setFont(getFont(109))
                    this._DT1 = str(round(max(0, 80 - this._GenINFO[250])))
                    graphics.drawString(
                        this._DT1,
                        round(884 - round(graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)), 319
                    )
                    this._DT1 = "1_in_" + ceil(80
                      / (1 + round(max(0, this._GenINFO[250])) / 100)
                      * 10) / 10 + "_chance"
                    graphics.drawString(
                        this._DT1,
                        round(848 - round(graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)), 184
                    )
                    this._DT1 = round(max(0, this._GenINFO[250])) + "%"
                    graphics.drawString(this._DT1, 875, 297)
                    if this._GenINFO[251] == 0:
                        graphics.setFont(getFont(220))
                        graphics.drawString("*", 811, 137)
                        graphics.drawString("275", 838, 140)
                    this._UIinventory15[69][5].set_alpha(1)
                    this._UIinventory15[69][6].set_alpha(1)
                this._DT1 = str(TimerDisplay(GlobalTime_value / 1000 + 30))
                this._UIinventory15[69][1].set_alpha(0.4)
        if this._GenINFO[251] == 2:
            if this._GenINFO[252] >= 1:
                graphics.setFont(getFont(223))
                graphics.drawString(
                    "YOU_GOT_A",
                    round(847 - round(graphics.font.getTextWidth("YOU_GOT_A")
                      / Engine.SCALE / 2)), 82
                )
                graphics.drawString(
                    "RIPTIDE!!!",
                    round(847 - round(graphics.font.getTextWidth("RIPTIDE!!!")
                      / Engine.SCALE / 2)), 98
                )
            else:
                graphics.setFont(getFont(315))
                graphics.drawString(
                    "Sorry,_not_this_time...",
                    round(847 - round(graphics.font.getTextWidth("Sorry,_not_this_time...")
                      / Engine.SCALE / 2)), 95
                )
            this._DT2 = "(Click_to_Confirm)"
            graphics.setFont(getFont(472))
            graphics.drawString(
                this._DT2,
                round(847 - round(graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE / 2)), 130
            )
        elif this._GenINFO[251] == 1:
            this._DT2 = "Good_luck..."
            graphics.setFont(getFont(472))
            graphics.drawString(
                this._DT2,
                round(847 - round(graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE / 2)), 130
            )
        graphics.setFont(getFont(472))
        graphics.drawString(
            this._DT1,
            round(662 - round(graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE / 2)), 152
        )
    if save.MenuType2 == 66:
        this._DT1 = "烦"
        if Summoning("VotingButtonColour", 0, 0) == 1:
            this._DT1 = "锵"
        if Summoning("VotingButtonColour", 0, 0) == 2:
            this._DT1 = "熟"
        if isMouseDown()
            and IsXYmouseWithinBounds(213, 314, 307, 348) == 1
            or save.OptionsListAccount[308] != 0
            or this._GenINFO[32] == 0:
            this._DT1 = "烤"
            if Summoning("VotingButtonColour", 0, 0) == 1:
                this._DT1 = "锯"
            if Summoning("VotingButtonColour", 0, 0) == 2:
                this._DT1 = "熔"
        graphics.alpha = 0.7
        graphics.setFont(getFont(319))
        graphics.drawString("THIS_WEEK'S", 29, 76)
        graphics.drawString("BONUS;", 52, 88)
        graphics.alpha = 1
        graphics.setFont(getFont(652))
        graphics.drawString(this._DT1, 217, 311)
        if this._GenINFO[32] != 0:
            this._UIinventory15[22].set_alpha(1)
            setYForImage(this._UIinventory15[22], round(69 + 61 * this._GenINFO[32]))
        for s in range(4):
            if this._UIinventory15On[24][s] == 1:
                if s == 0:
                    AdjustImgInst(
                        "width", this._UIinventory15[24][s], 200 + 30
                        * abs(Trigg("sin", 50, 0.75))
                    )
                    AdjustImgInst(
                        "height", this._UIinventory15[24][s], 200 + 30
                        * abs(Trigg("sin", 50, 0.75))
                    )
                else:
                    this._UIinventory15[24][s].set_rotation(23
                      * Trigg("sin", s / -10, 1.05))
        this._DN4 = 0
        for s in range(4):
            this._DRI = s
            if this._DRI == 0:
                this._DN2 = 342
                this._DN3 = 81
            else:
                this._DN2 = 266
                this._DN3 = 144 + 61 * (s - 1)
            graphics.setFont(getFont(109))
            this._DT1 = str(CustomLists.NinjaInfo[38 = VotingBonusz][round(3
              * this._GenINFO[31][floor(this._DRI)])])
            this._DT1 = StringTools.replace(
                this._DT1, "{",
                str(
                    round(
                        CustomLists.NinjaInfo[38 = VotingBonusz][round(1
                          + 3 * this._GenINFO[31][floor(this._DRI)])]
                        * Summoning("VotingBonuszMulti", 0, 0) * 10
                    ) / 10
                )
            )
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                StringTools.replace(
                    str(NotateNumber(1 + CustomLists.NinjaInfo[38 = VotingBonusz][round(1
                      + 3 * this._GenINFO[31][floor(this._DRI)])]
                      * Summoning("VotingBonuszMulti", 0, 0)
                      / 100, "MultiplierInfo")), "#", ""
                )
            )
            if save.PixelHelperActor[3].ActorEvents_201._GenINFO[58] < CustomLists.NinjaInfo[38 = VotingBonusz][round(2 + 3 * this._GenINFO[31][floor(this._DRI)])]:
                this._DT1 += "temp@杆"
                this._DN4 = 1
            this._DL1 = []
            this._DL1.push(270)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for index6 in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index6]),
                    round(this._DN2 - round(graphics.font.getTextWidth(str(this._DL2[index6]))
                      / Engine.SCALE / 2)), round(this._DN3
                      + (-8 * (len(this._DL2) - 1)
                      + 17 * index6))
                )
        if this._DN4 == 1:
            graphics.setFont(getFont(652))
            graphics.drawString("忙", 445, 3)
        if save.OptionsListAccount[308] != 0:
            for index7 in range(3):
                this._DN4 = this._GenINFO[34][index7]
                if this._DN4 >= this._GenINFO[34][0]
                    and this._DN4 >= this._GenINFO[34][1]
                    and this._DN4 >= this._GenINFO[34][2]:
                    graphics.setFont(getFont(324))
                elif this._GenINFO[34][0] >= this._DN4
                    and this._GenINFO[34][1] >= this._DN4
                    and this._GenINFO[34][2] >= this._DN4:
                    graphics.setFont(getFont(322))
                else:
                    graphics.setFont(getFont(323))
                this._DT1 = this._DN4 + "%"
                graphics.drawString(
                    this._DT1,
                    round(124 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), round(170
                      + 61 * index7)
                )
        if this._GenINFO[35] == 1:
            graphics.setFont(getFont(315))
            this._DT1 = "Leave_town_and_return!"
        else:
            graphics.setFont(getFont(109))
            this._DT1 = str(timeDisp2(604800
              - (save.TimeAway.GlobalTime
              + this._GenINFO[37] - 604800
              * floor((save.TimeAway.GlobalTime + this._GenINFO[37]) / 604800))))
        graphics.drawString(
            this._DT1,
            round(113 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 331
        )
        graphics.setFont(getFont(324))
        this._DT1 = str(NotateNumber(Summoning("VotingBonuszMulti", 0, 0), "MultiplierInfo"))
        graphics.drawString(
            this._DT1,
            round(410 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 331
        )
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `IsXYmouseWithinBounds`, `NotateNumber`, `RunCodeOfType`, `Summoning`, `Thingies`, `TimerDisplay`, `Trigg`, `charAt`, `drawString`, `enableActorDrawing`, `eventStatus`, `fontorealz`, `getTextWidth`, `get_alpha`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_rotation`, `split`, `timeDisp2`  
**Reads:** `CustomLists`, `InventoryOrder`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `TimeAway`  

### _event_6

**Inputs:** `graphics`, `t`, `i`

**Tables:** `NinjaInfo[41][*]`, `Owlz[*][0]`, `Owlz[*][4]`, `Owlz[*][5]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 90:
        this._DT1 = "率"
        if isMouseDown()
            and IsXYmouseWithinBounds(213, 314, 307, 348) == 1
            or save.OptionsListAccount[450] != 0
            or this._GenINFO[234] == 0:
            this._DT1 = "玄"
        graphics.alpha = 0.7
        graphics.setFont(getFont(319))
        graphics.drawString("THIS_WEEK'S", 29, 76)
        graphics.drawString("MULTI;", 52, 88)
        graphics.alpha = 1
        graphics.setFont(getFont(151))
        graphics.drawString(this._DT1, 238, 311)
        if this._GenINFO[234] != 0:
            this._UIinventory15[74].set_alpha(1)
            setYForImage(this._UIinventory15[74], round(69 + 61 * this._GenINFO[234]))
        for i in range(4):
            if this._UIinventory15On[76][i] == 1:
                if i == 0:
                    AdjustImgInst(
                        "width", this._UIinventory15[76][i], 200 + 30
                        * abs(Trigg("sin", 50, 0.75))
                    )
                    AdjustImgInst(
                        "height", this._UIinventory15[76][i], 200 + 30
                        * abs(Trigg("sin", 50, 0.75))
                    )
                else:
                    this._UIinventory15[76][i].set_rotation(23
                      * Trigg("sin", i / -10, 1.05))
        this._DN4 = 0
        for i in range(4):
            this._DRI = i
            if this._DRI == 0:
                this._DN2 = 342
                this._DN3 = 81
            else:
                this._DN2 = 266
                this._DN3 = 144 + 61 * (i - 1)
            graphics.setFont(getFont(109))
            this._DT1 = str(CustomLists.NinjaInfo[41 = MeritocBonusz][round(3
              * this._GenINFO[233][floor(this._DRI)])])
            this._DT1 = StringTools.replace(
                this._DT1, "{",
                str(
                    round(
                        CustomLists.NinjaInfo[41 = MeritocBonusz][round(1
                          + 3 * this._GenINFO[233][floor(this._DRI)])]
                        * Summoning("MeritocBonuszMulti", 0, 0) * 10
                    ) / 10
                )
            )
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                StringTools.replace(
                    str(NotateNumber(1 + CustomLists.NinjaInfo[41 = MeritocBonusz][round(1
                      + 3 * this._GenINFO[233][floor(this._DRI)])]
                      * Summoning("MeritocBonuszMulti", 0, 0)
                      / 100, "MultiplierInfo")), "#", ""
                )
            )
            this._DL1 = []
            this._DL1.push(345)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for index in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index]),
                    round(this._DN2 + 30 - round(graphics.font.getTextWidth(str(this._DL2[index]))
                      / Engine.SCALE / 2)), round(this._DN3
                      + (-8 * (len(this._DL2) - 1)
                      + 17 * index))
                )
        if this._DN4 == 1:
            graphics.setFont(getFont(652))
            graphics.drawString("忙", 445, 3)
        if save.OptionsListAccount[450] != 0:
            for index2 in range(3):
                this._DN4 = this._GenINFO[236][index2]
                if this._DN4 >= this._GenINFO[236][0]
                    and this._DN4 >= this._GenINFO[236][1]
                    and this._DN4 >= this._GenINFO[236][2]:
                    graphics.setFont(getFont(324))
                elif this._GenINFO[236][0] >= this._DN4
                    and this._GenINFO[236][1] >= this._DN4
                    and this._GenINFO[236][2] >= this._DN4:
                    graphics.setFont(getFont(322))
                else:
                    graphics.setFont(getFont(323))
                this._DT1 = this._DN4 + "%"
                graphics.drawString(
                    this._DT1,
                    round(124 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), round(170
                      + 61 * index2)
                )
        if this._GenINFO[237] == 1:
            graphics.setFont(getFont(315))
            this._DT1 = "Leave_town_and_return!"
        else:
            graphics.setFont(getFont(109))
            this._DT1 = str(timeDisp2(604800
              - (save.TimeAway.GlobalTime
              + this._GenINFO[239] - 604800
              * floor((save.TimeAway.GlobalTime + this._GenINFO[239]) / 604800))))
        graphics.drawString(
            this._DT1,
            round(113 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 331
        )
        graphics.setFont(getFont(564))
        if Summoning("MeritocBonuszMulti", 0, 0) < 1:
            this._DT1 = round(100 * (Summoning("MeritocBonuszMulti", 0, 0) - 1)) + "%"
        else:
            this._DT1 = "+" + round(100 * (Summoning("MeritocBonuszMulti", 0, 0) - 1))
              + "%"
        graphics.drawString(
            this._DT1,
            round(486 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 332
        )
    if save.MenuType2 == 64:
        graphics.setFont(getFont(726))
        graphics.drawString("~", 926, 2)
        if save.CurrentMap != 42 and save.OptionsListAccount[266] == 1:
            graphics.setFont(getFont(726))
            graphics.drawString(
                ",", 713,
                round(130 + 4 * Trigg("sin", 1, 1.6))
            )
        for i in range(floor(this._GenINFO[0])): # walks save.OptionsListAccount[254..253 + floor(this._GenINFO[0])]
            this._DN2 = 213 - 97 * min(2, this._GenINFO[0] - 1 - 3 * floor(i / 3))
              + 194 * (i - 3 * floor(i / 3))
            this._DN3 = 144 - 59 * floor((this._GenINFO[0] - 1) / 3)
              + 118 * floor(i / 3)
            graphics.setFont(getFont(95))
            this._DT1 = str(CustomLists.Owlz[i][0])
            this._DL1 = this._DT1.split("|")
            temp = len(this._DL1)
            for index3 in range(temp):
                graphics.drawString(
                    str(this._DL1[index3]),
                    round(this._DN2 + (119 - graphics.font.getTextWidth(str(this._DL1[index3]))
                      / Engine.SCALE / 2)), round(this._DN3
                      + (21 - 7 * len(this._DL1)
                      + 15 * index3))
                )
            graphics.setFont(getFont(109))
            this._DT1 = str(CustomLists.Owlz[i][5])
            this._DT1 = StringTools.replace(
                this._DT1, "{",
                str(NotateNumber(pow(round(3 + 2 * Summoning("OwlMegafeather", 6, 0)), save.OptionsListAccount[258]
                  + 1), "Big"))
            )
            this._DT1 = StringTools.replace(
                this._DT1, "}",
                str(NotateNumber("1 0 5 10 0 5 1 20 0".split(" ")[i]
                  * save.OptionsListAccount[254
                  + i], "Big"))
            )
            this._DT1 = StringTools.replace(this._DT1, "@", str(floor(10000
              * (1 - 1 / (1 + 10 * save.OptionsListAccount[254 + i] / 100)))
              / 100))
            if i == 0 and Summoning("OwlMegafeather", 2, 0) == 1:
                this._DT1 += ",_and_lowers_all_costs_by_" + floor(
                    10000
                    * (
                        1 - 1
                        / (
                            1
                            + Summoning("OwlMegafeather", 2, 0)
                            * save.OptionsListAccount[254] / 100
                        )
                    )
                ) / 100 + "%"
            this._DL1 = []
            this._DL1.push(168)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for temp in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[temp]),
                    round(this._DN2 + 97 - round(graphics.font.getTextWidth(str(this._DL2[temp]))
                      / Engine.SCALE / 2)), round(this._DN3
                      + (61 - 8 * (len(this._DL2) - 1)
                      + 16 * temp))
                )
            this._DN1 = Summoning("OwlCost", i, 0)
            if save.OptionsListAccount[253] < this._DN1:
                graphics.setFont(getFont(473))
                if this._GenINFO[4][i] == 1:
                    this._GenINFO[4][i] = 0
                    setFilterForImage(
                        this._UIinventory15[2][i],
                        createBrightnessFilter(-25)
                    )
            else:
                graphics.setFont(getFont(472))
                if this._GenINFO[4][i] == 0:
                    this._GenINFO[4][i] = 1
                    clearFiltersForImage(this._UIinventory15[2][i])
            this._DT1 = if this._DN1 < 9999999
                then str(CommaNotation(ceil(this._DN1)))
                else str(NotateNumber(this._DN1, "Big"))
            graphics.drawString(
                this._DT1,
                round(this._DN2 + 164 - round(graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE)), round(this._DN3
                  + 93)
            )
            this._DN1 = save.OptionsListAccount[254 + i]
            this._DT1 = "誠" + this._DN1
            if this._DN1 < 100:
                graphics.setFont(getFont(95))
            elif this._DN1 < 250:
                graphics.setFont(getFont(650))
            elif this._DN1 < 500:
                graphics.setFont(getFont(651))
            else:
                graphics.setFont(getFont(652))
            graphics.drawString(this._DT1, round(this._DN2 + 13), round(this._DN3 + 91))
            graphics.setFont(getFont(652))
            this._DT1 = str(this._GenINFO[2]).charAt(i)
            graphics.drawString(this._DT1, round(this._DN2 + 6), round(this._DN3 + 3))
        graphics.setFont(getFont(336))
        this._DN1 = this._FeatherDisp
        this._DT1 = if this._DN1 < 9999999
            then str(CommaNotation(ceil(this._DN1)))
            else str(NotateNumber(this._DN1, "Big"))
        graphics.drawString("í", round(738 + 13 * len(this._DT1) / 2), 58)
        graphics.drawString(this._DT1, round(743 - 13 * len(this._DT1) / 2), 70)
        if this._GenINFO[0] < 4:
            graphics.setFont(getFont(223))
            this._DT1 = "Produce_" + round(
                Summoning("OwlNextUpgReq", this._GenINFO[0], 0)
                - save.OptionsListAccount[263]
            ) + "_more_feathers_to_unlock_the_next_upgrade"
            graphics.drawString(
                this._DT1,
                round(309 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 366
            )
            if save.OptionsListAccount[254] < 3:
                graphics.setFont(getFont(472))
                this._DT1 = "축"
                graphics.drawString(
                    this._DT1, 290,
                    round(271 + 4 * Trigg("sin", 0, 2))
                )
                this._DT1 = "Buy_this_to_start_making_feathers!"
                graphics.drawString(
                    this._DT1, 311,
                    round(278 + 4 * Trigg("sin", 0, 2))
                )
            elif save.OptionsListAccount[254] < 10:
                graphics.setFont(getFont(472))
                this._DT1 = "Keep_generating_feathers_until_you_unlock_the_next_upgrade..."
                graphics.drawString(
                    this._DT1,
                    round(309 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 279
                )
                this._DT1 = "Next_upgrade_will_give_you_bonuses_for_the_rest_of_the_game!"
                graphics.drawString(
                    this._DT1,
                    round(309 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 298
                )
                this._DT1 = "You_always_generate_feathers_now._Exit_whenever_and_come_back_soon!"
                graphics.drawString(
                    this._DT1,
                    round(309 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 332
                )
        graphics.setFont(getFont(652))
        graphics.drawString("ù", 13, 379)
        this._DN1 = save.OptionsListAccount[263]
        if this._GenINFO[0] >= 9:
            graphics.setFont(getFont(80))
            this._DT1 = "]"
            graphics.drawString(
                this._DT1,
                round(309 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 389
            )
            AdjustImgInst("width", this._UIinventory15[1], 55500)
            AdjustImgInst("height", this._UIinventory15[1], 133)
        else:
            this._DN2 = Summoning("OwlNextUpgReq", this._GenINFO[0], 0)
            if this._DN1 >= this._DN2:
                this._GenINFO[0] = round(this._GenINFO[0] + 1)
                this._GenINFO[1] = 1
            this._DT1 = str(round(this._DN1))
            if this._DN1 >= 1000000:
                this._DT1 = str(NotateNumber(this._DN1, "Big"))
            this._DT2 = str(round(this._DN2))
            if this._DN2 >= 1000000:
                this._DT2 = str(NotateNumber(this._DN2, "Big"))
            this._DT1 += "/" + this._DT2
            graphics.setFont(getFont(80))
            graphics.drawString(
                this._DT1,
                round(309 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 389
            )
            if this._UIinventory15On[1] == 1:
                AdjustImgInst("width", this._UIinventory15[1], 55600
                  * min(1, this._DN1 / this._DN2))
                AdjustImgInst("height", this._UIinventory15[1], 133)
        for i in range(8):
            this._DN1 = 0
            this._DN2 = round(25 + 146 * floor(i / 2))
            this._DN3 = round(406 + 24 * (i - 2 * floor(i / 2)))
            this._DT1 = str(CustomLists.Owlz[i][4])
            if i > 0 and i < 7:
                this._DN1 = Summoning("OwlBonuses", round(i - 1), 0)
            if i == 0:
                this._DN1 = Summoning("OwlFeatherRate", 0, 0)
                this._DT1 = str(CustomLists.Owlz[i][4])
                this._DT1 = if this._DN1 < 1000
                    then StringTools.replace(this._DT1, "{", str(NotateNumber(this._DN1, "Small"))) else if this._DN1 < 100000 then StringTools.replace(this._DT1, "{", str(floor(this._DN1)))
                    else StringTools.replace(this._DT1, "{", str(NotateNumber(this._DN1, "Big")))
            elif i == 7:
                this._DN1 = save.OptionsListAccount[264 = Orion shiny feathers owned]
                this._DT1 = if this._DN1 < 1000000000
                    then StringTools.replace(this._DT1, "{", str(CommaNotation(floor(this._DN1))))
                    else StringTools.replace(this._DT1, "{", str(NotateNumber(this._DN1, "Big")))
            this._DT1 = StringTools.replace(this._DT1, "{", str(this._DN1))
            if this._DN1 > 0:
                graphics.setFont(getFont(109))
                graphics.drawString(this._DT1, round(this._DN2
                  + 26), round(this._DN3 + 8))
            else:
                graphics.setFont(getFont(652))
                graphics.drawString("Ë", this._DN2, this._DN3)
        if save.OptionsListAccount[262] > 0:
            if save.OptionsListAccount[262] > 10:
                graphics.setFont(getFont(652))
                this._DT1 = str(round(save.OptionsListAccount[262] - 10))
                graphics.drawString(
                    this._DT1,
                    round(945 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), 388
                )
            if this._GenINFO[5] == -1:
                graphics.setFont(getFont(223))
                graphics.drawString("Select_a_Megafeather_for_details...", 669, 434)
            else:
                if this._GenINFO[5] == 0 or this._GenINFO[5] == 3:
                    graphics.setFont(getFont(322))
                elif this._GenINFO[5] == 1 or this._GenINFO[5] == 99:
                    graphics.setFont(getFont(244))
                elif this._GenINFO[5] == 8 or this._GenINFO[5] == 9:
                    graphics.setFont(getFont(652))
                elif this._GenINFO[5] == 2 or this._GenINFO[5] == 4:
                    graphics.setFont(getFont(323))
                elif this._GenINFO[5] == 6 or this._GenINFO[5] == 99:
                    graphics.setFont(getFont(319))
                elif this._GenINFO[5] == 5 or this._GenINFO[5] == 99:
                    graphics.setFont(getFont(151))
                else:
                    graphics.setFont(getFont(74))
                if save.OptionsListAccount[262] > 10 and this._GenINFO[5] == 9:
                    this._DT1 = str(this._GenINFO[6]).split(",")[floor(this._GenINFO[5])]
                      + ("temp" + round(save.OptionsListAccount[262] - 10)
                      + "_Megafeather")
                else:
                    this._DT1 = str(this._GenINFO[6]).split(",")[floor(this._GenINFO[5])]
                      + "_Megafeather"
                graphics.drawString(
                    this._DT1,
                    round(784 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(419
                      - 3 * floor(this._GenINFO[5] / 8))
                )
                graphics.setFont(getFont(109))
                this._DT1 = str(str(this._GenINFO[7]).split("|")[floor(this._GenINFO[5])])
                this._DT1 = StringTools.replace(this._DT1, "{", str(round(10
                  * (6 + 0.5 * (save.OptionsListAccount[262] - 10)))
                  / 10))
                this._DL1 = []
                this._DL1.push(310)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                for index4 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index4]),
                        round(785 - round(graphics.font.getTextWidth(str(this._DL2[index4]))
                          / Engine.SCALE / 2)), round(-8
                          * (len(this._DL2) - 1)
                          + 16 * index4 + 444)
                    )
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `IsXYmouseWithinBounds`, `NotateNumber`, `Summoning`, `Trigg`, `charAt`, `drawString`, `getTextWidth`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_rotation`, `split`, `timeDisp2`  
**Reads:** `CurrentMap`, `CustomLists`, `MenuType2`, `OptionsListAccount`, `TimeAway`  

### _event_8

**Inputs:** `graphics`, `t`, `i`

**Tables:** `Owlz[*][0]`, `Owlz[*][4]`, `Owlz[*][5]`, `Owlz[*][6]`

```python
if this.wrapper.enabled and save.MenuType2 == 65:
    graphics.setFont(getFont(726))
    if save.OptionsListAccount[279] > 0:
        if save.OptionsListAccount[279] > 8 and this._GenINFO[16] == -1:
            graphics.drawString(")", 926, 204)
        else:
            graphics.drawString(")", 926, round(145
              + 65 * floor((min(12, save.OptionsListAccount[279]) - 1) / 4)))
    else:
        graphics.drawString(")", 926, 2)
    if save.CurrentMap != 73:
        graphics.setFont(getFont(726))
        if Bubbastuff("BubbaUnlocked", 0, 0) == 1:
            graphics.drawString(
                "%", 849,
                round(302 + 4 * Trigg("sin", 1, 1.6))
            )
        else:
            graphics.drawString("(", 849, round(302 + 4 * Trigg("sin", 1, 1.6)))
    if save.OptionsListAccount[287] == 1:
        graphics.setFont(getFont(80))
        graphics.drawString(
            floor(
                100
                * min(
                    1,
                    max(
                        0,
                        save.OptionsListAccount[305]
                        / Summoning("RooCatchREQ_T", 0, 0)
                    )
                )
            ) + "%", 433, 102
        )
    elif save.OptionsListAccount[268] > 0:
        graphics.setFont(getFont(80))
        graphics.drawString(
            floor(
                100
                * min(
                    1,
                    max(
                        0,
                        save.OptionsListAccount[288]
                        / Summoning("RooCatchREQ", 0, 0)
                    )
                )
            ) + "%", 116, 102
        )
        if save.OptionsListAccount[270] > 0:
            this._DN1 = 100
                * max(
                    0,
                    save.OptionsListAccount[289]
                    / Summoning("RooCatchREQ_S", 0, 0)
                )
            this._DT1 = if this._DN1 > 100000 then NotateNumber(this._DN1, "Big")
              + "%" else floor(this._DN1)
              + "%"
            if (this._DN1 > 90 or this._DN1 < 10) and this._DN1 < 100:
                this._DT1 = floor(10 * this._DN1) / 10 + "%"
            graphics.drawString(
                this._DT1,
                round(392 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 102
            )
    if this._GenINFO[30] > 1
        and save.OptionsListAccount[280] < 100
        and save.OptionsListAccount[287] == 0:
        graphics.setFont(getFont(109))
        this._DT1 = "Click_the_pond_to_manually_catch_a_fish!"
        graphics.drawString(
            this._DT1,
            round(234 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 124
        )
    if save.OptionsListAccount[279] >= 1:
        graphics.setFont(getFont(652))
        this._DT1 = "\\"
        if save.OptionsListAccount[287] == 1:
            this._DT1 = "<"
        graphics.drawString(this._DT1, 12, 15)
    if save.OptionsListAccount[274] > 0:
        graphics.setFont(getFont(652))
        if this._GenINFO[28] == 1:
            this._DT1 = "/"
            if save.OptionsListAccount[279] >= 1:
                graphics.setFont(getFont(101))
                graphics.drawString(
                    "D", 138,
                    round(44 + 3 * Trigg("sin", 0.4, 1.2))
                )
                graphics.setFont(getFont(652))
        elif save.OptionsListAccount[290] > 0:
            this._DT1 = "!"
        else:
            this._DT1 = "`"
        if save.OptionsListAccount[287] == 0:
            graphics.drawString(this._DT1, 222, 93)
        if this._GenINFO[28] == 1:
            for index in range((len(this._UIinventory15[17]) - 8)): # walks save.OptionsListAccount[291..290 + (len(this._UIinventory15[17]) - 8)]
                graphics.setFont(getFont(95))
                this._DN4 = index
                this._DT1 = "誠" + round(save.OptionsListAccount[291 + index])
                graphics.drawString(
                    this._DT1,
                    round(53 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2 + 128
                      * floor(index)), 446
                )
                if save.OptionsListAccount[290] > 0:
                    setYForImage(
                        this._UIinventory15[17][index + 8], 413 + 5
                        * Trigg("sin", -0.1 * index, 1.55
                          + 0.05 * pow(-1, index)
                          * index)
                    )
                else:
                    setYForImage(this._UIinventory15[17][index + 8], 414)
                graphics.setFont(getFont(109))
                if this._DN4 == 0:
                    graphics.setFont(getFont(475))
                elif this._DN4 == 1:
                    graphics.setFont(getFont(223))
                elif this._DN4 == 2:
                    graphics.setFont(getFont(137))
                elif this._DN4 == 3:
                    graphics.setFont(getFont(315))
                this._DT1 = str(str(this._GenINFO[29]).split("|")[floor(this._DN4)])
                this._DT1 = StringTools.replace(this._DT1, "{", str(round(100
                  * Summoning("RooRESETbon", this._DN4, 0))
                  / 100))
                this._DL1 = []
                this._DL1.push(80)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                for index2 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index2]),
                        round(116 + 128 * this._DN4
                          - round(graphics.font.getTextWidth(str(this._DL2[index2]))
                          / Engine.SCALE / 2)), round(432
                          - 8 * (len(this._DL2) - 1)
                          + 16 * index2)
                    )
    if save.OptionsListAccount[270] > 0 and save.OptionsListAccount[287] == 0:
        graphics.setFont(getFont(652))
        if save.OptionsListAccount[289] >= Summoning("RooCatchREQ_S", 0, 0):
            graphics.drawString("龙", 390, 87)
        if this._GenINFO[22] == 1:
            if this._GenINFO[26] == 1:
                graphics.drawString("SHINY_FISH_MACHINE_BROKE..._RE_ENTER_MAP", 100, 430)
                graphics.alpha = 0.4
            graphics.drawString("大", 29, 414)
        graphics.alpha = 1
        if this._GenINFO[22] >= 1:
            graphics.setFont(getFont(650))
            if this._UIinventory15On[17][8] == 1:
                graphics.alpha = 100 * this._UIinventory15[17][8].get_alpha() / 100
            for index3 in range(len(this._GenINFO[27])):
                if this._GenINFO[27][index3] > 0.5:
                    this._DT1 = str(NotateNumber(this._GenINFO[27][index3], "Big"))
                    graphics.drawString(
                        this._DT1,
                        round(101 + 48 * index3
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 447
                    )
        graphics.alpha = 1
        graphics.setFont(getFont(486))
        if Summoning("RooShinyMulti", -1, 0) < 1000:
            this._DT1 = "Total_Multi;" + StringTools.replace(
                str(NotateNumber(Summoning("RooShinyMulti", -1, 0), "MultiplierInfo")), "#", ""
            ) + "x"
        elif Summoning("RooShinyMulti", -1, 0) < 10000000:
            this._DT1 = "Total_Multi;"
              + CommaNotation(Summoning("RooShinyMulti", -1, 0))
              + "x"
        else:
            this._DT1 = "Total_Multi;" + NotateNumber(
                Summoning("RooShinyMulti", -1, 0), "Big"
            ) + "x"
        graphics.drawString(
            this._DT1,
            round(577 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 26
        )
        for n in range(6): # walks save.OptionsListAccount[281..286]
            graphics.setFont(getFont(80))
            this._DN1 = save.OptionsListAccount[281 + n]
            if this._DN1 <= 0:
                graphics.setFont(getFont(652))
                graphics.drawString("À", round(round(487 + 92 * floor(n / 3))), round(39
                  + 25 * (n - 3 * floor(n / 3))))
            else:
                graphics.setFont(getFont(80))
                this._DT1 = if this._DN1 < 10000 then str(round(this._DN1)) else str(NotateNumber(this._DN1, "Big"))
                this._DN2 = 0
                if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 28:
                    this._DN2 = graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE - 28
                graphics.drawString(this._DT1, round(round(503 + 92 * floor(n / 3))
                  + (0 - this._DN2)), round(51
                  + 25 * (n - 3 * floor(n / 3))))
                this._DN1 = Summoning("RooShinyMulti", n, 0)
                this._DT1 = if this._DN1 < 10 then StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "") else if this._DN1 < 100 then str(floor(10
                  * this._DN1) / 10) else str(floor(this._DN1))
                this._DT1 += "而"
                if this._DN1 >= 10:
                    graphics.setFont(getFont(652))
                elif this._DN1 >= 5:
                    graphics.setFont(getFont(651))
                elif this._DN1 >= 2:
                    graphics.setFont(getFont(650))
                else:
                    graphics.setFont(getFont(95))
                graphics.drawString(
                    this._DT1,
                    round(round(575 + 92 * floor(n / 3))
                      + -graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE), round(42
                      + 25 * (n - 3 * floor(n / 3)))
                )
    this._DN3 = this._GenINFO[12]
    if save.OptionsListAccount[287] == 1:
        this._DN3 = Summoning("RooTarOwned", 0, 0)
    for n in range(floor(this._DN3)): # walks save.OptionsListAccount[268..267 + floor(this._DN3)], save.OptionsListAccount[297..296 + floor(this._DN3)]
        this._DN2 = 262 - 83 * min(3, this._GenINFO[12] - 1 - 4 * floor(n / 4))
          + 166 * (n - 4 * floor(n / 4))
        this._DN3 = 210 - 46 * floor((this._GenINFO[12] - 1) / 4) + 92 * floor(n / 4)
        if save.OptionsListAccount[287] == 1:
            this._DN2 = 262 - 83 * min(3, Summoning("RooTarOwned", 0, 0)
              - 1 - 4 * floor(n / 4)) + 166
              * (n - 4 * floor(n / 4))
            this._DN3 = 191 - 67 * floor((Summoning("RooTarOwned", 0, 0) - 1) / 4)
              + 134 * floor(n / 4)
        graphics.setFont(getFont(95))
        this._DT1 = str(CustomLists.Owlz[n + 9][0])
        if save.OptionsListAccount[287] == 1:
            this._DT1 = str(CustomLists.Owlz[n + 21][0])
        this._DL1 = this._DT1.split("|")
        for temp in range(len(this._DL1)):
            graphics.drawString(
                str(this._DL1[temp]),
                round(this._DN2 + (111 - graphics.font.getTextWidth(str(this._DL1[temp]))
                  / Engine.SCALE / 2)),
                round(this._DN3 + (16 + 4
                  * save.OptionsListAccount[287]
                  - 7 * len(this._DL1) + 14
                  * temp))
            )
        graphics.setFont(getFont(109))
        this._DT1 = str(CustomLists.Owlz[n + 9][5])
        if save.OptionsListAccount[287] == 1:
            this._DT1 = str(CustomLists.Owlz[n + 21][5])
        this._DN4 = round(268 + 29 * save.OptionsListAccount[287] + n)
        this._DT1 = StringTools.replace(
            this._DT1, "{",
            str(CommaNotation(save.OptionsListAccount[floor(this._DN4)]
              * CustomLists.Owlz[floor(n
              + (9 + 12 * save.OptionsListAccount[287]))][6]))
        )
        this._DT1 = StringTools.replace(this._DT1, "]", str(round(100
          + save.OptionsListAccount[floor(this._DN4)]
          * CustomLists.Owlz[floor(n + (9 + 12 * save.OptionsListAccount[287]))][6])
          / 100))
        this._DT1 = StringTools.replace(
            this._DT1, "~",
            str(NotateNumber(100 * (1 - 1
              / (1 + save.OptionsListAccount[floor(this._DN4)] * CustomLists.Owlz[floor(n + (9 + 12 * save.OptionsListAccount[287]))][6] / 100)), "Small"))
        )
        this._DT1 = StringTools.replace(
            this._DT1, "?",
            str(NotateNumber(CustomLists.Owlz[floor(n
              + (9 + 12 * save.OptionsListAccount[287]))][6]
              * (save.OptionsListAccount[floor(this._DN4)]
              / (40 + save.OptionsListAccount[floor(this._DN4)])), "Small"))
        )
        if n == 7
            and save.OptionsListAccount[287] == 0
            and save.OptionsListAccount[275] > 4
            and save.OptionsListAccount[279] < 6:
            this._DT1 = "Pond_full,_no_space_for_more_buddies."
        this._DL1 = []
        this._DL1.push(139)
        this._DL1.push(0)
        this._DL1.push("")
        this._Fonto = getFont(109)
        this._DL1.push(this._Fonto)
        this._DL2 = linesofText(this._DT1, this._DL1)
        for temp in range(len(this._DL2)):
            graphics.drawString(
                str(this._DL2[temp]),
                round(this._DN2 + 84 - round(graphics.font.getTextWidth(str(this._DL2[temp]))
                  / Engine.SCALE / 2)),
                round(this._DN3 + (44 + 26
                  * save.OptionsListAccount[287]
                  - 8 * (len(this._DL2) - 1)
                  + 16 * temp))
            )
        this._DN1 = Summoning("RooCost", n, 0)
        if save.OptionsListAccount[287] == 1:
            this._DN1 = Summoning("RooCost_T", n, 0)
        if save.OptionsListAccount[267] < this._DN1
            and save.OptionsListAccount[287] == 0
            or save.OptionsListAccount[296] < this._DN1
            and save.OptionsListAccount[287] == 1:
            graphics.setFont(getFont(473))
            if save.OptionsListAccount[287] == 1:
                if this._GenINFO[15][n + 12] == 1:
                    this._GenINFO[15][n + 12] = 0
                    setFilterForImage(
                        this._UIinventory15[10][n + 12],
                        createBrightnessFilter(-25)
                    )
            elif this._GenINFO[15][n] == 1:
                this._GenINFO[15][n] = 0
                setFilterForImage(
                    this._UIinventory15[10][n],
                    createBrightnessFilter(-25)
                )
        else:
            graphics.setFont(getFont(472))
            if save.OptionsListAccount[287] == 1:
                if this._GenINFO[15][n + 12] == 0:
                    this._GenINFO[15][n + 12] = 1
                    clearFiltersForImage(this._UIinventory15[10][n + 12])
            elif this._GenINFO[15][n] == 0:
                this._GenINFO[15][n] = 1
                clearFiltersForImage(this._UIinventory15[10][n])
        this._DT1 = if this._DN1 < 9999999
            then str(CommaNotation(ceil(this._DN1)))
            else str(NotateNumber(this._DN1, "Big"))
        graphics.drawString(
            this._DT1,
            round(this._DN2 + 136 - round(graphics.font.getTextWidth(this._DT1)
              / Engine.SCALE)),
            round(this._DN3 + (70 + 36 * save.OptionsListAccount[287]))
        )
        this._DN1 = save.OptionsListAccount[268 + n]
        if save.OptionsListAccount[287] == 1:
            this._DN1 = save.OptionsListAccount[297 + n]
        this._DT1 = "誠" + this._DN1
        if this._DN1 < 100:
            graphics.setFont(getFont(95))
        elif this._DN1 < 250:
            graphics.setFont(getFont(650))
        elif this._DN1 < 500:
            graphics.setFont(getFont(651))
        else:
            graphics.setFont(getFont(652))
        graphics.drawString(
            this._DT1, round(this._DN2 + 13),
            round(this._DN3 + (68 + 36 * save.OptionsListAccount[287]))
        )
        graphics.setFont(getFont(652))
        this._DT1 = str(this._GenINFO[14]).charAt(round(n
          + 12 * save.OptionsListAccount[287]))
        graphics.drawString(this._DT1, round(this._DN2 + 6), round(this._DN3 + 3))
    graphics.setFont(getFont(336))
    this._DN1 = this._FishDisp
    if save.OptionsListAccount[296] < 0:
        save.OptionsListAccount[296] = 0
    if save.OptionsListAccount[287] == 1:
        this._DN1 = save.OptionsListAccount[296]
    this._DT1 = if this._DN1 < 9999999
        then str(CommaNotation(ceil(this._DN1)))
        else str(NotateNumber(this._DN1, "Big"))
    this._DN2 = 0
    if "," not in this._DT1 and len(this._DT1) > 4:
        this._DN2 = 1.5 * len(this._DT1)
    this._DT2 = "Ç"
    if save.OptionsListAccount[287] == 1:
        this._DT2 = "ú"
    if save.OptionsListAccount[279] > 8 and this._GenINFO[16] != -1:
        this._UIinventory15[11].set_alpha(0)
    else:
        graphics.drawString(this._DT2, round(774
          + this._DN2 + 13 * len(this._DT1)
          / 2), 229)
        graphics.drawString(this._DT1, round(772 - 13 * len(this._DT1) / 2), 238)
        this._UIinventory15[11].set_alpha(1)
    if save.OptionsListAccount[287] == 1:
        AdjustImgInst("width", this._UIinventory15[15], 0)
    else:
        if this._GenINFO[12] < 5:
            if this._GenINFO[28] == 1 and save.OptionsListAccount[290] > 0:
                graphics.setFont(getFont(223))
                this._DT1 = "You_have_unspent_points!_Tap_any_reset_spiral_to_upgrade_it!"
            else:
                graphics.setFont(getFont(475))
                this._DT1 = "Catch_more_fish_to_unlock_the_next_upgrade"
            graphics.drawString(
                this._DT1,
                round(349 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 371
            )
        graphics.setFont(getFont(652))
        graphics.drawString("Ä", 13, 393)
        this._DN1 = save.OptionsListAccount[280]
        if this._GenINFO[28] == 1:
            graphics.setFont(getFont(80))
            this._DT1 = save.OptionsListAccount[290] + "temp~"
            graphics.drawString(
                this._DT1,
                round(349 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 399
            )
            AdjustImgInst("width", this._UIinventory15[15], 0)
            AdjustImgInst("height", this._UIinventory15[15], 133)
        elif this._GenINFO[12] >= 12:
            graphics.setFont(getFont(80))
            this._DT1 = "]"
            graphics.drawString(
                this._DT1,
                round(349 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 399
            )
            AdjustImgInst("width", this._UIinventory15[15], 63300)
            AdjustImgInst("height", this._UIinventory15[15], 133)
        else:
            this._DN2 = Summoning("RooNextUpgReq", this._GenINFO[12], 0)
            if this._DN1 >= this._DN2:
                this._GenINFO[12] = round(this._GenINFO[12] + 1)
                this._GenINFO[13] = 1
            this._DT1 = str(round(this._DN1))
            if this._DN1 >= 1000000:
                this._DT1 = str(NotateNumber(this._DN1, "Big"))
            this._DT2 = str(round(this._DN2))
            if this._DN2 >= 1000000:
                this._DT2 = str(NotateNumber(this._DN2, "Big"))
            this._DT1 += "/" + this._DT2
            graphics.setFont(getFont(80))
            graphics.drawString(
                this._DT1,
                round(349 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 399
            )
            if this._UIinventory15On[15] == 1:
                AdjustImgInst("width", this._UIinventory15[15], 63300
                  * min(1, this._DN1 / this._DN2))
                AdjustImgInst("height", this._UIinventory15[15], 133)
    if this._GenINFO[22] == 0 and this._GenINFO[28] == 0:
        for index4 in range(8):
            this._DN1 = 0
            this._DN2 = round(33 + 160 * floor(index4 / 2))
            this._DN3 = round(413 + 24 * (index4 - 2 * floor(index4 / 2)))
            this._DT1 = str(CustomLists.Owlz[9 + index4][4])
            if index4 > 0:
                this._DN1 = Summoning("RooBonuses", round(index4 - 1), 0)
            if index4 == 0:
                this._DN1 = Summoning("RooCatchFishQTY", 0, 0)
                    * (60 / Summoning("RooCatchREQ", 0, 0))
                this._DT1 = str(CustomLists.Owlz[9 + index4][4])
                this._DT1 = if this._DN1 < 1000
                    then StringTools.replace(this._DT1, "{", str(NotateNumber(this._DN1, "Small"))) else if this._DN1 < 100000 then StringTools.replace(this._DT1, "{", str(floor(this._DN1)))
                    else StringTools.replace(this._DT1, "{", str(NotateNumber(this._DN1, "Big")))
            this._DT1 = if this._DN1 > 100 then StringTools.replace(this._DT1, "{", str(CommaNotation(this._DN1))) else StringTools.replace(this._DT1, "{", str(round(10
              * this._DN1) / 10))
            if this._DN1 > 0:
                if index4 == 0 and save.OptionsListAccount[287] == 1:
                    graphics.setFont(getFont(652))
                    graphics.drawString("=", 32, 416)
                    this._DN1 = 3600 / Summoning("RooCatchREQ_T", 0, 0)
                    this._DT1 = StringTools.replace("{/hour", "{", str(NotateNumber(this._DN1, "Small")))
                graphics.setFont(getFont(109))
                if this._DN1 > 10 and "Effici" in this._DT1:
                    this._DT1 = StringTools.replace(this._DT1, "Fish_Efficiency", "Fishing_Eff.")
                graphics.drawString(this._DT1, round(this._DN2
                  + 26), round(this._DN3 + 8))
            else:
                graphics.setFont(getFont(652))
                graphics.drawString(">", this._DN2, this._DN3)
    if save.OptionsListAccount[279] > 0:
        if save.OptionsListAccount[279] < 9 or this._GenINFO[16] != -1:
            this._UIinventory15[20].set_alpha(1)
        else:
            this._UIinventory15[20].set_alpha(0)
        this._DN4 = round(73 + 65 * floor((min(12, save.OptionsListAccount[279]) - 1)
          / 4))
        setYForImage(this._UIinventory15[20], this._DN4)
        if save.OptionsListAccount[279] > 12:
            graphics.setFont(getFont(652))
            this._DT1 = str(round(save.OptionsListAccount[279] - 12))
            graphics.drawString(
                this._DT1,
                round(944 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 181
            )
        if this._GenINFO[16] == -1:
            if save.OptionsListAccount[279] < 9:
                graphics.setFont(getFont(475))
                graphics.drawString("Select_a_Megafish_for_details...", 725, round(this._DN4
                  + 28))
        else:
            if this._GenINFO[16] == 3 or this._GenINFO[16] == 4:
                graphics.setFont(getFont(322))
            elif this._GenINFO[16] == 1 or this._GenINFO[16] == 8:
                graphics.setFont(getFont(244))
            elif this._GenINFO[16] == 8 or this._GenINFO[16] == 11:
                graphics.setFont(getFont(652))
            elif this._GenINFO[16] == 2 or this._GenINFO[16] == 4:
                graphics.setFont(getFont(323))
            elif this._GenINFO[16] == 6 or this._GenINFO[16] == 99:
                graphics.setFont(getFont(564))
            elif this._GenINFO[16] == 9 or this._GenINFO[16] == 99:
                graphics.setFont(getFont(151))
            else:
                graphics.setFont(getFont(74))
            if save.OptionsListAccount[279] > 12 and this._GenINFO[16] == 11:
                this._DT1 = str(this._GenINFO[17]).split(",")[floor(this._GenINFO[16])]
                  + ("temp" + round(save.OptionsListAccount[279] - 12) + "_Megafish")
            else:
                this._DT1 = str(this._GenINFO[17]).split(",")[floor(this._GenINFO[16])]
                  + "_Megafish"
            graphics.drawString(
                this._DT1,
                round(819 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), round(round(this._DN4 + 7))
            )
            graphics.setFont(getFont(109))
            this._DT1 = str(str(this._GenINFO[18]).split("|")[floor(this._GenINFO[16])])
            this._DT1 = StringTools.replace(this._DT1, "{", str(round(10
              * (3.5 + 0.25 * (save.OptionsListAccount[279] - 12)))
              / 10))
            this._DL1 = []
            this._DL1.push(241)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for index5 in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index5]),
                    round(821 - round(graphics.font.getTextWidth(str(this._DL2[index5]))
                      / Engine.SCALE / 2)), round(this._DN4
                      + 37 + (-8 * (len(this._DL2) - 1)
                      + 15 * index5))
                )
```

**Uses:** `AdjustImgInst`, `Bubbastuff`, `CommaNotation`, `NotateNumber`, `Summoning`, `Trigg`, `charAt`, `drawString`, `getTextWidth`, `get_alpha`, `linesofText`, `push`, `setFont`, `set_alpha`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `MenuType2`, `OptionsListAccount`  

### _event_9

**Inputs:** `graphics`, `t`, `i`

**Tables:** `HolesInfo[24][*]`, `HolesInfo[28][*]`, `HolesInfo[29][0]`, `HolesInfo[30][*]`, `HolesInfo[31][*]`, `HolesInfo[32][*]`, `HolesInfo[44][0]`, `HolesInfo[45][*]`, `HolesInfo[46][0]`, `HolesInfo[59][*]`, `HolesInfo[60][*]`, `LampWishes[*][0]`, `LampWishes[*][4]`

```python
Holes_entry4 = save.Holes[11][19]
Holes_entry3 = save.Holes[9][floor(this._DN3)]
Holes_entry2 = save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]
Holes_entry = save.Holes[7][round(Holes_entry2)]
if this.wrapper.enabled and save.CurrentMap == 216:
    t = save.OtherPlayers
    if t[str(save.UserInfo[0])].getY() > 500:
        if str(Holes_entry2) in ["3", "9", "12", "18"]:
            if save.MenuType == 0 or save.MenuType == 6:
                graphics.setFont(getFont(109))
                this._DT1 = str(this._GenINFO[74])
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(str(this._GenINFO[75]))
                      / Engine.SCALE / 2), 191
                )
            else:
                this._GenINFO[74] = ""
        if save.MenuType2 == 69:
            if Holes_entry2 == 8:
                graphics.setFont(getFont(251))
                this._DT1 = "THE_GLOOMIE_GROTTO"
                graphics.drawString(
                    this._DT1,
                    round(483 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 43
                )
                graphics.setFont(getFont(259))
                this._DT1 = "COLONY_" + round(save.Holes[11][26] + 1)
                graphics.drawString(
                    this._DT1,
                    round(483 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 66
                )
                graphics.setFont(getFont(652))
                this._DT1 = "言" + save.Holes[7][8] + "本"
                graphics.drawString(
                    this._DT1,
                    round(483 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 159
                )
                if Holes("CanFightMatriarch", 0, 0) == 1:
                    graphics.setFont(getFont(315))
                    this._DT1 = NotateNumber(
                        Holes("MonarchHP", 0, 0), "Big"
                    ) + "@褒"
                    graphics.drawString(
                        this._DT1,
                        round(483 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), 130
                    )
            if Holes_entry2 == 6:
                this._DN1 = round(this._UIinventory15[44][0].get_x() / Engine.SCALE)
                this._DN2 = this._UIinventory15[44][0].get_y() / Engine.SCALE
                graphics.alpha = round(100 * this._UIinventory15[44][0].get_alpha())
                  / 100
                graphics.setFont(getFont(251))
                this._DT1 = "THE_LAMP"
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 170 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 8)
                )
                graphics.setFont(getFont(652))
                this._DT1 = "言" + save.Holes[7][6] + "本"
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 170 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 201)
                )
                graphics.setFont(getFont(336))
                if this._GenINFO[115] == -1:
                    this._DT1 = "SELECT_A_WISH..."
                    this._DT2 = "What_would_you_like_to_wish_for_m'lord?"
                else:
                    this._DT1 = str(CustomLists.LampWishes[floor(this._GenINFO[115])][0])
                    this._DT2 = str(CustomLists.LampWishes[floor(this._GenINFO[115])][4])
                    if this._GenINFO[115] == 1:
                        this._DT2 = if this._GenINFO[124] == 1 then StringTools.replace(this._DT2, "|", "冶_Reset_Conjuror_PTS_Invested_决") else if this._GenINFO[124] == 0 then StringTools.replace(this._DT2, "|", "帽_Reset_All_Opals_Invested_决") else if this._GenINFO[124] == 2 then StringTools.replace(this._DT2, "|", "冶_Reset_Jar_Collectible_Enchantment_LVs_决") else StringTools.replace(this._DT2, "|", "冶_Reset_All_Summoning_Doublers_常")
                    if this._GenINFO[115] == 3:
                        this._DT2 = if this._GenINFO[125] == 1 then StringTools.replace(this._DT2, "|", "冶_Justice_Monument_决") else if this._GenINFO[125] == 2 then StringTools.replace(this._DT2, "|", "冶_Wisdom_Monument") else StringTools.replace(this._DT2, "|", "Bravery_Monument_决")
                    if not (this._GenINFO[115] != 4
                        and this._GenINFO[115] != 6
                        and this._GenINFO[115] != 8
                        and this._GenINFO[115] != 10
                        and this._GenINFO[115] != 11):
                        this._DT2 = StringTools.replace(this._DT2, "{", str(floor(Holes("LampBonuses", floor((this._GenINFO[115] - 4 + floor(this._GenINFO[115] / 11)) / 2), 0))))
                        this._DT2 = StringTools.replace(this._DT2, "}", str(floor(Holes("LampBonuses", floor((this._GenINFO[115] - 4 + floor(this._GenINFO[115] / 11)) / 2), 1))))
                        this._DT2 = StringTools.replace(this._DT2, "~", str(floor(Holes("LampBonuses", floor((this._GenINFO[115] - 4 + floor(this._GenINFO[115] / 11)) / 2), 2))))
                    this._DT2 = StringTools.replace(
                        this._DT2, "#",
                        StringTools.replace(
                            str(NotateNumber(1 + Holes("LampBonuses", 99, 0)
                              / 100, "MultiplierInfo")), "#", ""
                        )
                    )
                    this._DT2 = StringTools.replace(
                        this._DT2, "$",
                        StringTools.replace(
                            str(NotateNumber(1 + Holes("LampBonuses", 99, 0)
                              / 400, "MultiplierInfo")), "#", ""
                        )
                    )
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + 170 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 29)
                )
                graphics.setFont(getFont(109))
                this._DL1 = []
                this._DL1.push(300)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT2, this._DL1)
                for index in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index]),
                        round(this._DN1 + 170 - graphics.font.getTextWidth(str(this._DL2[index]))
                          / Engine.SCALE / 2), round(this._DN2
                          + 94 + (-9 * (len(this._DL2) - 1) + 18 * index))
                    )
                graphics.setFont(getFont(222))
                this._DT1 = CommaNotation(save.Holes[11][25]) + "{"
                if this._GenINFO[115] == -1:
                    this._DN3 = 0
                    this._DT2 = "Average_Wishes_earned_per_day;"
                      + round(100 * Holes("LampWishPerDay", 0, 0))
                      / 100
                else:
                    this._DN3 = -60
                    this._DT2 = "COST;" + Holes("LampWishCost", this._GenINFO[115], 0)
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 + (170 + this._DN3)
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(this._DN2
                      + 148)
                )
                graphics.setFont(getFont(223))
                graphics.drawString(
                    this._DT2,
                    round(this._DN1 + (170 + this._DN3)
                      - graphics.font.getTextWidth(this._DT2)
                      / Engine.SCALE / 2), round(this._DN2
                      + 174)
                )
                graphics.alpha = 1
            if Holes_entry2 == 5:
                if save.OptionsListAccount[405] == 0:
                    graphics.setFont(getFont(101))
                    graphics.drawString("WX", 327, 180)
                    graphics.alpha = max(min(300 * Trigg("sin", 0, 1.6), 100), 0) / 100
                    graphics.setFont(getFont(6))
                    graphics.drawString(
                        "逊",
                        round(324 + 330 * abs(Trigg("sin", 0, 0.8))), 112
                    )
                    graphics.alpha = 0.8
                    graphics.setFont(getFont(109))
                    graphics.drawString(
                        "Harp_Power_generates_over_time._You_have_"
                        + NotateNumber(
                            save.Holes[11][22], "Big"
                        ) + "%", 332, 280
                    )
                    graphics.alpha = 1
                graphics.setFont(getFont(251))
                this._DT1 = "THE_HARP"
                graphics.drawString(
                    this._DT1,
                    round(103 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 19
                )
                graphics.setFont(getFont(652))
                this._DT1 = "言" + save.Holes[7][5] + "本"
                graphics.drawString(
                    this._DT1,
                    round(103 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 194
                )
                this._DN1 = max(save.Holes[11][22], this._GenINFO[112])
                this._DT1 = if this._DN1 < 100
                    then NotateNumber(this._DN1, "Small")
                      + "%" else if this._DN1 < 1000000
                    then CommaNotation(this._DN1) + "%"
                    else NotateNumber(this._DN1, "Big") + "%"
                if save.Holes[11][22] == 0:
                    graphics.setFont(getFont(652))
                    this._DN1 = 103 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 120) / 2
                    graphics.drawString(this._DT1, round(this._DN1 + 120), 39)
                else:
                    graphics.setFont(getFont(472))
                    if this._DN1 < 100:
                        graphics.setFont(getFont(473))
                    this._DN1 = 103 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 120) / 2
                    graphics.drawString(this._DT1, round(this._DN1 + 120), 41)
                graphics.setFont(getFont(650))
                graphics.drawString("少", round(this._DN1), 36)
                if save.Holes[11][20] < 1:
                    graphics.setFont(getFont(675))
                    graphics.drawString("F", 59, 63)
                else:
                    graphics.setFont(getFont(360))
                    this._DT1 = "<"
                    if save.Holes[11][21] == 0:
                        this._DT1 = "{"
                    graphics.drawString(this._DT1, 6, 82)
                    this._DT1 = ">"
                    if save.Holes[11][21] >= save.Holes[11][20]:
                        this._DT1 = "}"
                    graphics.drawString(this._DT1, 181, 82)
                    graphics.setFont(getFont(675))
                    graphics.drawString(
                        str(CustomLists.HolesInfo[44][0]).charAt(floor(save.Holes[11][21])), 3, 63
                    )
                graphics.setFont(getFont(675))
                graphics.drawString("Z", 2, 126)
                this._Fonto = getFont(137)
                if Holes("CanWeAfford_Harp", 0, 0) == 0:
                    this._Fonto = getFont(315)
                    graphics.drawString("G", 97, 163)
                graphics.setFont(this._Fonto)
                this._DT1 = str(NotateNumber(Holes("HarpNewNote_Cost", 0, 0), "TinyE"))
                graphics.drawString(
                    this._DT1,
                    round(57 - (this._Fonto.getTextWidth(this._DT1) / Engine.SCALE + 26)
                      / 2), 169
                )
                graphics.setFont(getFont(675))
                graphics.drawString(
                    str(CustomLists.HolesInfo[29][0]).charAt(round(10
                      + save.Holes[11][20])),
                    round(57 - (this._Fonto.getTextWidth(this._DT1)
                      / Engine.SCALE * -1 + 26)
                      / 2), 158
                )
                if save.Holes[11][20] >= 9:
                    graphics.drawString("!", 2, 126)
                graphics.setFont(getFont(544))
                this._DT1 = "m"
                if this._GenINFO[105] == 1:
                    this._DT1 = "n"
                graphics.drawString(this._DT1, round(142
                  + 32 * this._GenINFO[105]), 166)
                for n in range(floor(Holes("StringTypesOwned", 0, 0))): # walks save.Number2Letter[13..12 + floor(Holes("StringTypesOwned", 0, 0))]
                    graphics.setFont(getFont(675))
                    graphics.drawString(
                        str(save.Number2Letter[round(13 + n)]), 782, round(9 + 27 * n)
                    )
                    graphics.setFont(getFont(95))
                    if save.Holes[19][round(2 * n)] > 999:
                        graphics.setFont(getFont(652))
                    elif save.Holes[19][round(2 * n)] > 499:
                        graphics.setFont(getFont(651))
                    elif save.Holes[19][round(2 * n)] > 99:
                        graphics.setFont(getFont(650))
                    this._DT1 = "誠" + round(save.Holes[19][round(2 * n)])
                    graphics.drawString(
                        this._DT1,
                        round(835 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(11
                          + 27 * n)
                    )
                    graphics.setFont(getFont(80))
                    this._DT1 = NotateNumber(save.Holes[19][round(2 * n + 1)], "TinyE")
                      + ("/" + NotateNumber(Holes("HarpStringExpREQ", n, 0), "TinyE"))
                    graphics.drawString(
                        this._DT1,
                        round(949 + 8 * floor(len(this._DT1) / 11)
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE), round(15
                          + 27 * n)
                    )
                if this._GenINFO[105] == 0:
                    for index2 in range(floor(min(10, round(1 + save.Holes[11][20])))):
                        graphics.setFont(getFont(675))
                        graphics.drawString(
                            str(CustomLists.HolesInfo[29][0]).charAt(round(10
                              + index2)), round(239
                              + 56 * index2), 3 + 4
                            * Trigg("sin", -0.14 * index2, 1.3)
                        )
                        graphics.setFont(getFont(109))
                        this._DT1 = str(NotateNumber(save.Holes[9][round(10
                          + index2)], "Big"))
                        graphics.drawString(
                            this._DT1,
                            round(247 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2 + 56
                              * index2), 33
                        )
                else:
                    for index3 in range(floor(Holes("StringSlots", 0, 0))):
                        graphics.setFont(getFont(675))
                        graphics.drawString(
                            str(save.Number2Letter[round(13 + save.Holes[20][index3])]),
                            round(Holes("StringXpos", index3, 0) - 11),
                            round(11 + 4 * Trigg("sin", -0.14 * index3, 1))
                        )
                if this._GenINFO[109] >= 0:
                    graphics.setFont(getFont(675))
                    graphics.alpha = round(78 + 15 * Trigg("sin", 0, 4)) / 100
                    graphics.drawString(
                        str(save.Number2Letter[round(13
                          + this._GenINFO[109])]), getMouseX()
                        + -15, getMouseY() + -15
                    )
                    graphics.alpha = 1
                if this._UIinventory15[42][3].get_x() / Engine.SCALE < 960:
                    this._DN1 = round(this._UIinventory15[42][3].get_x() / Engine.SCALE)
                    this._DN2 = this._UIinventory15[42][3].get_y() / Engine.SCALE
                    graphics.setFont(getFont(109))
                    if this._GenINFO[110] == -1:
                        this._DT1 = "Tap_the_letter_above_a_string,_or_drag_any_letter"
                        graphics.drawString(
                            this._DT1,
                            round(this._DN1 + 170
                              - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(this._DN2
                              + 16)
                        )
                        this._DT1 = "from_the_side_to_a_string,_to_change_type!"
                        graphics.drawString(
                            this._DT1,
                            round(this._DN1 + 170
                              - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(this._DN2
                              + 35)
                        )
                    else:
                        this._DT1 = "(Values_based_on_your_current_Harp_Power_%)"
                        graphics.drawString(
                            this._DT1,
                            round(this._DN1 + 170
                              - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(this._DN2
                              + 25)
                        )
                    if save.Holes[11][23] == 1:
                        if this._GenINFO[110] == -1:
                            this._DT1 = "Click_a_string_type_above_to_see_info!_Also,_LV_bonuses_are_permanent_and_work_at_all_times!temp@___"
                        else:
                            this._DT1 = str(CustomLists.HolesInfo[45][floor(this._GenINFO[110])])
                            if this._GenINFO[110] == 0:
                                this._DT1 = StringTools.replace(
                                    this._DT1, "{",
                                    str(NotateNumber(Holes("HarpNoteProduced", 0, 0), "Big"))
                                )
                            elif this._GenINFO[110] == 1:
                                this._DT1 = StringTools.replace(
                                    this._DT1, "{",
                                    str(NotateNumber(100
                                      * Holes("HarpOpalOdds", 0, 0), "Small"))
                                )
                            elif this._GenINFO[110] == 3:
                                this._DT1 = StringTools.replace(
                                    this._DT1, "{",
                                    str(NotateNumber(Holes("HarpNoteProduced", 1, 0), "Big"))
                                )
                            elif this._GenINFO[110] == 5:
                                this._DT1 = StringTools.replace(
                                    this._DT1, "{",
                                    str(NotateNumber(Holes("HarpNoteProduced", 2, 0), "Big"))
                                )
                            elif this._GenINFO[110] == 4:
                                this._DT1 = StringTools.replace(
                                    this._DT1, "{",
                                    str(CommaNotation(Holes("HarpEXPgain", 0, 0)))
                                )
                            this._DT1 = StringTools.replace(
                                this._DT1, "}",
                                str(NotateNumber(Holes("HarpStringLVbonus", this._GenINFO[110], 0), "Big"))
                            )
                            this._DT1 = StringTools.replace(this._DT1, "|", str(round(100
                              * (1 + Holes("HarpStringLVbonus", this._GenINFO[110], 0) / 100))
                              / 100))
                            graphics.setFont(getFont(675))
                            graphics.drawString(
                                str(save.Number2Letter[round(13
                                  + this._GenINFO[110])]), round(this._DN1
                                  + 17), round(this._DN2
                                  + 52)
                            )
                            graphics.setFont(getFont(95))
                            this._DT2 = str(CustomLists.HolesInfo[46][0]).charAt(round(this._GenINFO[110]))
                            graphics.drawString(
                                this._DT2,
                                round(this._DN1 + (170
                                  - graphics.font.getTextWidth(this._DT2)
                                  / Engine.SCALE / 2)), round(this._DN2
                                  + 58)
                            )
                        graphics.setFont(getFont(472))
                        this._DL1 = []
                        this._DL1.push(285)
                        this._DL1.push(0)
                        this._DL1.push("")
                        this._Fonto = getFont(472)
                        this._DL1.push(this._Fonto)
                        this._DL2 = linesofText(this._DT1, this._DL1)
                        for index4 in range(len(this._DL2)):
                            if round(index4 + 1) == len(this._DL2)
                                and this._GenINFO[110] != -1:
                                graphics.setFont(getFont(223))
                                graphics.drawString(
                                    str(this._DL2[index4]),
                                    round(this._DN1 + 170
                                      - graphics.font.getTextWidth(str(this._DL2[index4]))
                                      / Engine.SCALE / 2), round(this._DN2
                                      + 128)
                                )
                            else:
                                graphics.drawString(
                                    str(this._DL2[index4]),
                                    round(this._DN1 + 170
                                      - graphics.font.getTextWidth(str(this._DL2[index4]))
                                      / Engine.SCALE / 2), round(this._DN2
                                      + 102 + (-10 * (len(this._DL2) - 1) + 20 * index4))
                                )
            if Holes_entry2 == 4:
                graphics.setFont(getFont(472))
                this._DT1 = str(["Ringing_the_Bell", "Pinging_the_Bell", "Cleaning_the_Bell", "Renewing_the_Bell"][floor(Holes_entry4)])
                graphics.drawString(
                    this._DT1,
                    round(234 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 37
                )
                graphics.setFont(getFont(223))
                if Holes_entry4 == 1:
                    graphics.setFont(getFont(137))
                elif Holes_entry4 == 2:
                    graphics.setFont(getFont(475))
                elif Holes_entry4 == 3:
                    graphics.setFont(getFont(352))
                if Holes("BellExpPerHR", Holes_entry4, 0) < 1000000:
                    this._DT1 = CommaNotation(Holes("BellExpPerHR", Holes_entry4, 0))
                      + "/hr"
                else:
                    this._DT1 = NotateNumber(
                        Holes("BellExpPerHR", Holes_entry4, 0), "Big"
                    ) + "/hr"
                graphics.drawString(
                    this._DT1,
                    round(262 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 28) / 2), 65
                )
                graphics.drawString(
                    "门",
                    round(234 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 28) / 2), 61
                )
                this._DT1 = NotateNumber(save.Holes[18][floor(2 * Holes_entry4)], "Big")
                  + ("/" + NotateNumber(Holes("BellEXPreq", Holes_entry4, 0), "Big"))
                graphics.drawString(
                    this._DT1,
                    round(90 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 113
                )
                graphics.setFont(getFont(33))
                if Holes("BellTypesOwned", 0, 0) >= 1:
                    if Holes_entry4 != 0:
                        graphics.drawString("<", 165, 61)
                    if Holes_entry4 != Holes("BellTypesOwned", 0, 0):
                        graphics.drawString(">", 287, 61)
                graphics.setFont(getFont(109))
                this._DT1 = str(["Ring_the_bell_to_get_+{_LV_of_a_random_bonus!", "Ping_the_bell_to_find_an_opal_instantly!", "Clean_the_bell_for_a_}%_chance_to_unlock_a_new_improvement_method!", "Renew_the_bell_to_reset_all_bonuses..._but_you_keep_improvement_methods_&_opals!"][floor(Holes_entry4)])
                this._DT1 = StringTools.replace(StringTools.replace(this._DT1, "}", str(floor(100 * Holes("BellMethodsNewODDS", 0, 0)))), "{", "1")
                this._DL1 = []
                this._DL1.push(135)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                for n in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[n]),
                        round(237 - graphics.font.getTextWidth(str(this._DL2[n]))
                          / Engine.SCALE / 2), round(-7.5
                          * (len(this._DL2) - 1)
                          + 15 * n + 111)
                    )
                for n in range(12):
                    graphics.setFont(getFont(223))
                    graphics.alpha = min(100, max(0, 100
                      * this._UIinventory15[43][n].get_alpha()))
                      / 100
                    this._DN1 = save.Holes[17][n]
                    this._DT1 = "Lv_" + this._DN1
                    graphics.drawString(
                        this._DT1,
                        round(69 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2 + (127
                          * floor(n / 2) + 187 * floor(n / 6))), round(187
                          + 64 * (n - 2 * floor(n / 2)))
                    )
                    graphics.setFont(getFont(319))
                    if this._DN1 >= 500 or this._DN1 >= 250:
                        graphics.setFont(getFont(324))
                    elif this._DN1 >= 100:
                        graphics.setFont(getFont(323))
                    elif this._DN1 >= 25:
                        graphics.setFont(getFont(322))
                    this._DN1 = round(100 * Holes("BellBonuss", n, 0)) / 100
                    this._DT1 = if this._DN1 > 999
                        then StringTools.replace(
                            StringTools.replace(
                                str(CustomLists.HolesInfo[59 = BellBonuss][2 * n]), "}",
                                StringTools.replace(str(NotateNumber(1
                                  + this._DN1 / 100, "MultiplierInfo")), "#", "")
                            ), "{",
                            str(NotateNumber(this._DN1, "Big"))
                        )
                        else StringTools.replace(
                            StringTools.replace(
                                str(CustomLists.HolesInfo[59 = BellBonuss][2 * n]), "}",
                                StringTools.replace(str(NotateNumber(1
                                  + this._DN1 / 100, "MultiplierInfo")), "#", "")
                            ), "{",
                            str(NotateNumber(this._DN1, "Small"))
                        )
                    graphics.drawString(
                        str(this._DT1.split("|")[0]),
                        round(69 - graphics.font.getTextWidth(str(this._DT1.split("|")[0]))
                          / Engine.SCALE / 2 + (127
                          * floor(n / 2) + 187 * floor(n / 6))), round(206
                          + 64 * (n - 2 * floor(n / 2)))
                    )
                    graphics.drawString(
                        str(this._DT1.split("|")[1]),
                        round(69 - graphics.font.getTextWidth(str(this._DT1.split("|")[1]))
                          / Engine.SCALE / 2 + (127
                          * floor(n / 2) + 187 * floor(n / 6))), round(226
                          + 64 * (n - 2 * floor(n / 2)))
                    )
                graphics.alpha = 1
                t = 0
                while t < 6:
                    n = t
                    t += 1
                    if n + 6 * this._GenINFO[100] < Holes("BellMethodsOwned", 0, 0):
                        graphics.setFont(getFont(675))
                        graphics.drawString("V", round(327
                          + 206 * (n - 3 * floor(n / 3))), round(27
                          + 70 * floor(n / 3)))
                        if Holes("BellUpgAfford", n + 6 * this._GenINFO[100], 0) == 0
                            or isMouseDown()
                            and IsXYmouseWithinBounds(round(485 + 206 * (n - 3 * floor(n / 3))) + -10, 46 + round(485 + 206 * (n - 3 * floor(n / 3))), round(53 + 70 * floor(n / 3)) + -10, 46 + round(53 + 70 * floor(n / 3))) == 1:
                            this._DT1 = "Y"
                        else:
                            this._DT1 = "W"
                        graphics.drawString(this._DT1, round(485
                          + 206 * (n - 3 * floor(n / 3))), round(53
                          + 70 * floor(n / 3)))
                        graphics.setFont(getFont(109))
                        this._DT1 = "Lv_" + save.Holes[16][floor(n
                          + 6 * this._GenINFO[100])]
                          + ":" + StringTools.replace(str(CustomLists.HolesInfo[60][floor(n
                          + 6 * this._GenINFO[100])]), "{", str(NotateNumber(Holes("BellMethodsQTY", n + 6 * this._GenINFO[100], 0), "Big")))
                        graphics.drawString(
                            this._DT1,
                            round(428.5 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2 + 206
                              * (n - 3 * floor(n / 3))), round(37
                              + 70 * floor(n / 3))
                        )
                        this._DN1 = Holes("BellCosts", n + 6 * this._GenINFO[100], 0)
                        this._DN4 = 0
                        if n + 6 * this._GenINFO[100] == 0:
                            this._DN2 = save.Money
                            save.DummyList = organizeCoinTXT(this._DN1)
                            for index5 in range(len(save.DummyList[0])):
                                graphics.setFont(getFont(33))
                                graphics.drawString(
                                    str(save.DummyList[0][index5]),
                                    round(
                                        410
                                        + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                                        * (len(save.DummyList[0]) / 2 - (index5 + 1))
                                    ), 53
                                )
                                if this._DN2 < this._DN1:
                                    graphics.setFont(getFont(74))
                                graphics.drawString(
                                    str(save.DummyList[1][index5]),
                                    round(
                                        420
                                        + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                                        * (len(save.DummyList[0]) / 2 - (index5 + 1))
                                    ), 70
                                )
                        elif n + 6 * this._GenINFO[100] == 2:
                            this._DN2 = save.Gaming[0]
                            graphics.setFont(getFont(472))
                            this._DT1 = NotateNumber(this._DN2, "Bits")
                              + ("/" + NotateNumber(this._DN1, "Bits"))
                            graphics.drawString(
                                this._DT1,
                                round(825 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), 65
                            )
                        elif n + 6 * this._GenINFO[100] == 4:
                            this._DN2 = save.Divinity[39]
                            graphics.setFont(getFont(472))
                            this._DT1 = NotateNumber(this._DN2, "Big")
                              + ("/" + NotateNumber(this._DN1, "Big") + "\\")
                            graphics.drawString(
                                this._DT1,
                                round(614 - graphics.font.getTextWidth(this._DT1)
                                  / Engine.SCALE / 2), 135
                            )
                        else:
                            if n + 6 * this._GenINFO[100] == 1:
                                this._DN3 = 3
                                this._DN2 = Holes_entry3
                            elif n + 6 * this._GenINFO[100] == 3:
                                this._DN3 = 14
                                this._DN2 = Holes_entry3
                            elif n + 6 * this._GenINFO[100] == 5:
                                this._DN3 = 25
                                this._DN2 = Holes_entry3
                            graphics.setFont(getFont(109))
                            if this._DN2 < this._DN1:
                                graphics.setFont(getFont(315))
                            this._DT1 = NotateNumber(max(0, this._DN2), "Big")
                              + ("/" + NotateNumber(this._DN1, "Big"))
                            graphics.drawString(
                                this._DT1,
                                round(411 + 206 * (n
                                  - 3 * floor(n / 3))
                                  - (getFont(109).getTextWidth(this._DT1)
                                  / Engine.SCALE + 26)
                                  / 2), round(70 * floor(n
                                  / 3) + 66)
                            )
                            graphics.setFont(getFont(675))
                            graphics.drawString(
                                str(CustomLists.HolesInfo[29][0]).charAt(floor(this._DN3)),
                                round(206 * (n - 3 * floor(n / 3))
                                  + 413 - (getFont(109).getTextWidth(this._DT1)
                                  / Engine.SCALE * -1
                                  + 26) / 2), round(55
                                  + 70 * floor(n / 3)
                                  + this._DN4)
                            )
                graphics.setFont(getFont(652))
                graphics.drawString("警", 389, 175)
                this._DT1 = "计" + Holes_entry + "本"
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 176
                )
            if str(Holes_entry2) in ["3", "9", "12", "18"]:
                if Holes_entry2 == 3:
                    this._DRI = 0
                    graphics.setFont(getFont(244))
                    this._Fonto = getFont(650)
                elif Holes_entry2 == 9:
                    this._DRI = 1
                    graphics.setFont(getFont(251))
                    this._Fonto = getFont(652)
                elif Holes_entry2 == 12:
                    this._DRI = 2
                    graphics.setFont(getFont(707))
                    graphics.drawString("Q", 21, 18)
                    graphics.setFont(getFont(151))
                    this._Fonto = getFont(651)
                else:
                    this._DRI = 3
                    graphics.setFont(getFont(108))
                    this._Fonto = getFont(95)
                this._DT1 = str(CustomLists.HolesInfo[24][round(this._DRI + 4)])
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 61
                )
                graphics.setFont(getFont(652))
                this._DT1 = "言" + Holes_entry + "本"
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 145
                )
                graphics.setFont(getFont(650))
                graphics.drawString("\\", 371, 78)
                graphics.setFont(getFont(675))
                graphics.drawString(
                    str(save.Number2Letter[round(this._DRI + 34)]), 377, 88
                )
                graphics.setFont(getFont(324))
                this._DN1 = Holes("MonumentRewardMulti", this._DRI, 0)
                if this._DN1 < 1:
                    this._DN1 = 0
                this._DT1 = "temp" + round(10 * this._DN1) / 10 + "#"
                graphics.drawString(
                    this._DT1,
                    round(534 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 110
                )
                graphics.setFont(getFont(223))
                this._DN4 = 0
                for n in range(10):
                    this._DN1 = Holes("MonumentROGbonuses", this._DRI, n)
                    if this._DN1 > 0:
                        this._DT1 = "(Lv." + save.Holes[15][floor(n + 10 * this._DRI)] + ")temp"
                          + StringTools.replace(StringTools.replace(StringTools.replace(str(CustomLists.HolesInfo[32][floor(n + 10 * this._DRI)]), "|", "temp"), "{", str(round(this._DN1))), "}", StringTools.replace(str(NotateNumber(1 + this._DN1 / 100, "MultiplierInfo")), "#", ""))
                        graphics.drawString(
                            this._DT1,
                            round(771 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(67
                              + 18 * this._DN4)
                        )
                        this._DN4 += 1
                graphics.setFont(this._Fonto)
                this._DT1 = CommaNotation(save.Holes[14][round(2 * this._DRI)])
                  + "_HOURS"
                graphics.drawString(
                    this._DT1,
                    round(179 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 56
                )
                t = 0
                while t < 8:
                    n = t
                    t += 1
                    if n < save.Holes[14][round(1 + 2 * this._DRI)]:
                        graphics.setFont(getFont(472))
                        this._DT1 = str(CustomLists.HolesInfo[31][floor(n
                          + 8 * this._DRI)])
                        this._DT1 = StringTools.replace(StringTools.replace(StringTools.replace(this._DT1, "~", '"'), "}", str(CommaNotation(Holes("Bravery_MaxDMG", 0, 0)))), "{", str(CommaNotation(Holes("Bravery_MinDMG", 0, 0))))
                        this._DT1 = StringTools.replace(this._DT1, "$", str(Holes("J_StartCoins", 0, 0)))
                        this._DT1 = StringTools.replace(this._DT1, "#", str(Holes("W_attempts", 0, 0)))
                        if this._UIinventory15[43][round(8 * n)].get_alpha() > 0:
                            graphics.alpha = min(100, max(0, 100
                              * (1 - this._UIinventory15[43][round(8 * n)].get_alpha())))
                              / 100
                        graphics.drawString(
                            this._DT1,
                            round(179 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(round(85 + 30 * n))
                        )
                    else:
                        graphics.alpha = 0.6
                        if save.Holes[14][round(2 * this._DRI)] < CustomLists.HolesInfo[30][n]:
                            graphics.setFont(getFont(319))
                            this._DT1 = CommaNotation(CustomLists.HolesInfo[30][n])
                              + "_HOURS_REQ_TO_UNLOCK"
                            this._DN4 = 0
                        else:
                            graphics.setFont(getFont(75))
                            this._DT1 = "This_brick_is_weak!_Click_to_remove!"
                            this._DN4 = 7 * Trigg("sin", 0, 2.2)
                        graphics.drawString(
                            this._DT1,
                            round(179 + this._DN4
                              - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2), round(round(87 + 30 * n))
                        )
                    graphics.alpha = 1
            if Holes_entry2 == 2:
                graphics.setFont(getFont(109))
                graphics.alpha = 0.5
                for n in range(floor(Holes("AmpStonesOwned", 0, 0))):
                    if isMouseDown()
                        and this._UIinventory15On[43][n] == 1
                        and IsXYmouseWithinBounds(round(414 + 40 * n), round(460 + 40 * n), round(56 + -11.5 * pow(-1, n)), round(102 + -11.5 * pow(-1, n))) == 1:
                        if this._GenINFO[56] == -1:
                            this._GenINFO[56] = n
                        if this._GenINFO[56] == n:
                            this._GenINFO[57] += 1
                    graphics.drawString(
                        str(save.Holes[12][n]), round(40
                          * n + (pow(-1, 1 + n) + 1)
                          / 2 * -54 + 456), round(77
                          + -28 * pow(-1, n))
                    )
                graphics.alpha = 1
                this._DN1 = Holes("AmpMulti", 0, 0)
                graphics.setFont(getFont(222))
                this._DT1 = StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "x")
                graphics.drawString(
                    this._DT1,
                    round(471 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 151
                )
                graphics.setFont(getFont(472))
                this._DT1 = if this._GenINFO[58] == -1 then "" else str(CustomLists.HolesInfo[28][floor(2
                  * this._GenINFO[58])])
                graphics.drawString(
                    this._DT1,
                    round(625 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 128
                )
                graphics.setFont(getFont(109))
                this._DT1 = if this._GenINFO[58] == -1 then "Double_click_an_amplifier_to_@_increase_its_charge!temp@_Hold_down_to_reset_its_charge._@___" else if this._GenINFO[58] == 7
                    then StringTools.replace(
                        str(CustomLists.HolesInfo[28][floor(1
                          + 2 * this._GenINFO[58])]), "{",
                        str(NotateNumber(Holes("AmpDebuff", this._GenINFO[58], 0), "Small"))
                    )
                    else StringTools.replace(
                        str(CustomLists.HolesInfo[28][floor(1
                          + 2 * this._GenINFO[58])]), "{",
                        str(NotateNumber(Holes("AmpDebuff", this._GenINFO[58], 0), "Big"))
                    )
                this._DL1 = []
                this._DL1.push(212)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                for n in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[n]),
                        round(632 - graphics.font.getTextWidth(str(this._DL2[n]))
                          / Engine.SCALE / 2), round(-8
                          * (len(this._DL2) - 1)
                          + 17 * n + 156)
                    )
                graphics.setFont(getFont(259))
                this._DT1 = "`" + CommaNotation(save.Holes[11][8])
                graphics.drawString(
                    this._DT1,
                    round(313 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 55
                )
                graphics.alpha = (60 + 10 * Trigg("sin", 0, 2)) / 100
                graphics.setFont(getFont(475))
                this._DT1 = "Next_Opal_at_"
                  + CommaNotation(Holes("HoundNextOpalScoreReq", 0, 0))
                graphics.drawString(
                    this._DT1,
                    round(313 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 80
                )
                graphics.alpha = 1
                graphics.setFont(getFont(244))
                this._DT1 = "THE_DAWG_DEN"
                graphics.drawString(
                    this._DT1,
                    round(313 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 34
                )
                graphics.setFont(getFont(675))
                graphics.drawString("A", 246, 104)
                graphics.alpha = 1
                graphics.setFont(getFont(652))
                this._DT1 = "言" + Holes_entry + "本"
                graphics.drawString(
                    this._DT1,
                    round(313 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 165
                )
```

**Uses:** `CommaNotation`, `Holes`, `IsXYmouseWithinBounds`, `NotateNumber`, `Trigg`, `charAt`, `drawString`, `getTextWidth`, `getY`, `get_alpha`, `get_x`, `get_y`, `indexOf`, `linesofText`, `organizeCoinTXT`, `push`, `setFont`, `split`  
**Reads:** `CurrentMap`, `CustomLists`, `Divinity`, `DummyList`, `Gaming`, `GetPlayersUsernames`, `Holes`, `MenuType`, `MenuType2`, `Money`, `Number2Letter`, `OptionsListAccount`, `OtherPlayers`, `UserInfo`  

### _event_Events

**Inputs:** `e`

**Tables:** `CompanionDB[*][0]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 70:
        if this._UIinventory15On[53][0] == 0:
            if "ValOn" == FirebaseStorage.getServerVarLoadString("EventActive"):
                save.OptionsListAccount[337] = 1
            this._GenINFO[148] = -1
            this._UIinventory15[53][4] = addImgInst("WheelInfo.png")
            attachImageToActor(this._UIinventory15[53][4], this.actor, 5, -130, 1)
            this._UIinventory15On[53][4] = 1
            moveImageTo(this._UIinventory15[53][4], 5, -10, 1.4, Easing.quadOut)
            this._GenINFO[147] = 0
            if this._GenINFO[213] == 0:
                this._UIinventory15[53][0] = addImgInst("EventWheel_0.png")
                GrowImgInstREAL(this._UIinventory15[53][0], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory15[53][0], this.actor, 195, -430, 1)
                this._UIinventory15On[53][0] = 1
                this._UIinventory15[53][1] = addImgInst("WheelPointer.png")
                GrowImgInstREAL(this._UIinventory15[53][1], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory15[53][1], this.actor, 395, -430, 1)
                this._UIinventory15On[53][1] = 1
                moveImageTo(this._UIinventory15[53][0], 195, 31, 1.1, Easing.quadOut)
                moveImageTo(this._UIinventory15[53][1], 395, -21, 1.1, Easing.quadOut)
            elif this._GenINFO[213] == 1:
                this._UIinventory15[53][0] = addImgInst("Blank.png")
                attachImageToActor(this._UIinventory15[53][0], this.actor, 0, 0, 1)
                this._UIinventory15On[53][0] = 1
                this._UIinventory15[53][1] = addImgInst("Blank.png")
                attachImageToActor(this._UIinventory15[53][1], this.actor, 0, 0, 1)
                this._UIinventory15On[53][1] = 1
                if len(this._UIinventory15[68]) < 25:
                    this._UIinventory15[68] = []
                    this._UIinventory15On[68] = []
                    for s in range(27):
                        this._UIinventory15[68].push(addImgInst("Blank.png"))
                    for s in range(53):
                        this._GenINFO[212].push(0)
                this._UIinventory15[68][0] = addImgInst("PrizeCard1.png")
                this._UIinventory15[68][1] = addImgInst("PrizeCard0.png")
                for s in range(25):
                    this._UIinventory15On[68][round(s
                      + 2)] = addImgInst("PrizeCardWin"
                      + randomInt(0, 5) + ".png")
                this._GenINFO[212][0] = 0
                this._GenINFO[212][1] = 0
                this._GenINFO[212][2] = 0
                this._GenINFO[212][3] = 0
                this._GenINFO[212][4] = 0
                this._GenINFO[212][5] = 0
                this._GenINFO[212][6] = 0
                this._GenINFO[212][7] = 0
                this._GenINFO[212][8] = 0
                this._GenINFO[212][9] = 0
                this._GenINFO[212][10] = 0
                this._GenINFO[212][11] = 0
                this._GenINFO[212][12] = 0
                this._GenINFO[212][13] = 0
                this._GenINFO[212][14] = 0
                this._GenINFO[212][15] = 0
                this._GenINFO[212][16] = 0
                this._GenINFO[212][17] = 0
                this._GenINFO[212][18] = 0
                this._GenINFO[212][19] = 0
                this._GenINFO[212][20] = 0
                this._GenINFO[212][21] = 0
                this._GenINFO[212][22] = 0
                this._GenINFO[212][23] = 0
                this._GenINFO[212][24] = 0
                for s in range(25):
                    this._GenINFO[212][round(s + 25)] = 0
                this._GenINFO[212][50] = 3
                runLater(1500, this.actor):
                    this._GenINFO[212][50] = 0
                this._GenINFO[212][51] = getExternalImage("PrizeCard1.png").clone()
                this._GenINFO[212][52] = getExternalImage("PrizeCard0.png").clone()
                attachImageToActor(this._UIinventory15[68][0], this.actor, 235, -400, 1)
                this._UIinventory15On[68][0] = 1
                attachImageToActor(this._UIinventory15[68][1], this.actor, 235, -400, 1)
                this._UIinventory15On[68][1] = 1
                moveImageTo(this._UIinventory15[68][0], 235, 26, 1.1, Easing.quadOut)
                moveImageTo(this._UIinventory15[68][1], 235, 26, 1.1, Easing.quadOut)
            elif this._GenINFO[213] == 2:
                this._GenINFO[227] = 0
                this._UIinventory15[53][0] = addImgInst("Event_Summer.png")
                GrowImgInstREAL(this._UIinventory15[53][0], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory15[53][0], this.actor, 224, -430, 1)
                this._UIinventory15On[53][0] = 1
                moveImageTo(this._UIinventory15[53][0], 224, 15, 1.1, Easing.quadOut)
            elif this._GenINFO[213] == 3:
                this._UIinventory15[53][0] = addImgInst("Event_PegBoard.png")
                GrowImgInstREAL(this._UIinventory15[53][0], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory15[53][0], this.actor, 224, -430, 1)
                this._UIinventory15On[53][0] = 1
                moveImageTo(this._UIinventory15[53][0], 224, 15, 1.1, Easing.quadOut)
                if len(this._UIinventory15[81]) < 10:
                    for s in range(6):
                        this._UIinventory15[81].push(addImgInst("Event_PegBucket"
                          + s + ".png"))
                        GrowImgInstREAL(this._UIinventory15[81][s], 1, 1, 1, "OriginCentered")
                    for s in range(30):
                        this._UIinventory15[81].push(addImgInst("Blank.png"))
                    for s in range(len(this._UIinventory15[81])):
                        this._UIinventory15On[81].push(0)
            elif this._GenINFO[213] == 4:
                this._UIinventory15[53][0] = addImgInst("Event_CardBoard.png")
                GrowImgInstREAL(this._UIinventory15[53][0], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory15[53][0], this.actor, 224, -430, 1)
                this._UIinventory15On[53][0] = 1
                moveImageTo(this._UIinventory15[53][0], 224, 15, 1.1, Easing.quadOut)
                this._GenINFO[271] = []
                if len(this._UIinventory15[81]) < 10:
                    for s in range(52):
                        this._UIinventory15[81].push(addImgInst("CardPlaying"
                          + s + ".png"))
                        GrowImgInstREAL(this._UIinventory15[81][s], 1, 1, 1, "OriginCentered")
                        GrowImgInstREAL(this._UIinventory15[81][s], 140, 140, 0.1, "none")
                    this._UIinventory15[81].push(addImgInst("Blank.png"))
                    for s in range(len(this._UIinventory15[81])):
                        this._UIinventory15On[81].push(0)
            this._UIinventory15[53][2] = addImgInst("WheelPrizes.png")
            attachImageToActor(this._UIinventory15[53][2], this.actor, 636, -430, 1)
            moveImageTo(this._UIinventory15[53][2], 636, -1, 1.3, Easing.quadOut)
            this._UIinventory15On[53][2] = 1
            this._UIinventory15[53][3] = addImgInst("WheelWin.png")
            attachImageToActor(this._UIinventory15[53][3], this.actor, 655, 131, 1)
            this._UIinventory15[53][3].set_alpha(0)
            this._UIinventory15On[53][3] = 1
            this._UIinventory15[82] = addImgInst("WheelExclPetBG.png")
            attachImageToActor(this._UIinventory15[82], this.actor, 5, 136, 1)
            this._UIinventory15On[82] = 1
            save.DummyText = "a"
            save.DummyText3 = "PetInTerritoryBattle"
            createRecycledActor(
                getActorType(1), 50, 300, 0
            )
            getLastCreatedActor().enableActorDrawing()
            getLastCreatedActor().anchorToScreen()
            this._GenINFO[260] = getLastCreatedActor()
            this._DN1 = round(this._GenINFO[262])
            this._GenINFO[260].setAnimation(str(CustomLists.CompanionDB[floor(this._DN1)][0]))
            this._GenINFO[260].ActorEvents_1._MonsterType = str(CustomLists.CompanionDB[floor(this._DN1)][0])
            e = save.MonsterDefinitionsGET
            e = e[this._GenINFO[260].ActorEvents_1._MonsterType].DeathFrame
            this._GenINFO[260].ActorEvents_1._DeathFrame = e
            e = save.MonsterDefinitionsGET
            e = e[this._GenINFO[260].ActorEvents_1._MonsterType].MovingFrame
            this._GenINFO[260].ActorEvents_1._MovingFrame = e
            this._GenINFO[260].ActorEvents_1._LeashSize = 0
            this._GenINFO[260].setXCenter(55)
            this._GenINFO[260].setY(347 + -1 * this._GenINFO[260].getHeight())
            this._GenINFO[260].disableActorDrawing()
            this._UIinventory15[82].set_alpha(0)
            if FirebaseStorage.getMyStars() > 2999
                or FirebaseStorage.getCompanionGuarantee(601) > 0:
                this._GenINFO[259] = 1
        if this._UIinventory15On[53][0] == 1:
            if this._GenINFO[213] == 0:
                if this._GenINFO[147] == 0:
                    if this._GenINFO[144] >= 360:
                        this._GenINFO[144] -= 360 * floor(this._GenINFO[144] / 360)
                    this._GenINFO[145] = this._GenINFO[144] + 10
                if this._GenINFO[144] < this._GenINFO[145]:
                    if this._GenINFO[145] - this._GenINFO[144] < 600:
                        this._GenINFO[144] = min(this._GenINFO[144]
                          + min(40, max(0.025, (this._GenINFO[145] - this._GenINFO[144])
                          / max(15, 80 + (600 - (this._GenINFO[145] - this._GenINFO[144])) / 8))), this._GenINFO[145])
                    else:
                        this._GenINFO[144] = min(this._GenINFO[144]
                          + min(40, max(0.01, (this._GenINFO[145] - this._GenINFO[144])
                          / 80)), this._GenINFO[145])
                this._DN1 = this._GenINFO[144] - 360 * floor(this._GenINFO[144] / 360)
                this._DN2 = if this._GenINFO[241] == 0 then if this._DN1 < 14.6 then 6 else if this._DN1 < 65.1 then 5 else if this._DN1 < 103.3 then 6 else if this._DN1 < 150.2 then 5 else if this._DN1 < 194.4 then 6 else if this._DN1 < 244.9 then 5 else if this._DN1 < 274.3 then 6 else if this._DN1 < 302.7 then 4 else if this._DN1 < 313 then 3 else if this._DN1 < 314.5 then 0 else if this._DN1 < 323.2 then 3 else if this._DN1 < 345.1 then 4 else 6 else if this._GenINFO[241] == 1 then if this._DN1 < 10.5 then 6 else if this._DN1 < 32.9 then 4 else if this._DN1 < 60.5 then 3 else if this._DN1 < 63 then 0 else if this._DN1 < 87.5 then 3 else if this._DN1 < 109.2 then 4 else if this._DN1 < 128.4 then 6 else if this._DN1 < 176.8 then 4 else if this._DN1 < 183.6 then 1 else if this._DN1 < 219.1 then 4 else if this._DN1 < 240.3 then 6 else if this._DN1 < 276 then 4 else if this._DN1 < 301.4 then 2 else if this._DN1 < 303.9 then 0 else if this._DN1 < 334.1 then 3 else if this._DN1 < 354.7 then 4 else 6 else if this._DN1 < 20.7 then 0 else if this._DN1 < 193.6 then 2 else if this._DN1 < 336.5 then 1 else 0
                if this._GenINFO[146] != this._DN2:
                    this._GenINFO[146] = this._DN2
                    this._UIinventory15[53][1].set_rotation(-28
                      + min(max(0, 10 - (this._GenINFO[145] - this._GenINFO[144])
                      / 25), 10))
                    spinImageTo(this._UIinventory15[53][1], 0, 0.25, Easing.backOut)
                    if this._GenINFO[147] != 0:
                        PlaySound("aTick")
                this._UIinventory15[53][0].set_rotation(this._GenINFO[144])
                if this._GenINFO[147] == 1 and this._GenINFO[144] == this._GenINFO[145]:
                    if this._GenINFO[146] == 6:
                        this._GenINFO[241] = round(this._GenINFO[241] + 1)
                        PlaySound("aBling")
                        this._GenINFO[147] = 1
                        this._GenINFO[144] -= 360 * floor(this._GenINFO[144] / 360)
                        this._GenINFO[145] = randomFloatBetween(0, 360)
                          + 360 * (randomInt(25, 27) + 15 * this._GenINFO[241])
                        if this._UIinventory15On[53][0] == 1:
                            removeImage(this._UIinventory15[53][0])
                        if this._UIinventory15On[53][1] == 1:
                            removeImage(this._UIinventory15[53][1])
                        this._UIinventory15[53][0] = addImgInst("EventWheel_"
                          + round(this._GenINFO[241])
                          + ".png")
                        GrowImgInstREAL(this._UIinventory15[53][0], 1, 1, 1, "OriginCentered")
                        attachImageToActor(this._UIinventory15[53][0], this.actor, 195, 31, 1)
                        this._UIinventory15On[53][0] = 1
                        this._UIinventory15[53][1] = addImgInst("WheelPointer.png")
                        GrowImgInstREAL(this._UIinventory15[53][1], 1, 1, 1, "OriginCentered")
                        attachImageToActor(this._UIinventory15[53][1], this.actor, 395, -21, 1)
                        this._UIinventory15On[53][1] = 1
                    else:
                        setYForImage(this._UIinventory15[53][3], round(131
                          + 50 * this._GenINFO[146]))
                        this._UIinventory15[53][3].set_alpha(1)
                        fadeImageTo(this._UIinventory15[53][3], 0, 3, Easing.expoIn)
                        this._GenINFO[147] = 2
                        if this._GenINFO[146] == 0:
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 10)
                            save.OptionsListAccount[324] = round(save.OptionsListAccount[324]
                              + 10)
                            GiveItem(
                                "EquipmentNametag30", 1,
                                new StringMap()
                            )
                            PlaySound("Comp_PetWin3")
                        elif this._GenINFO[146] == 1:
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 4)
                            save.OptionsListAccount[324] = round(save.OptionsListAccount[324]
                              + 4)
                            save.OptionsListAccount[74] = round(save.OptionsListAccount[74]
                              + 500)
                            PlaySound("Comp_PetWin2")
                        elif this._GenINFO[146] == 2:
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 3)
                            save.OptionsListAccount[324] = round(save.OptionsListAccount[324]
                              + 2)
                            GiveItem(
                                "GemP37", 30,
                                new StringMap()
                            )
                            PlaySound("Comp_PetWin2")
                        elif this._GenINFO[146] == 3:
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 2)
                            save.OptionsListAccount[324] = round(save.OptionsListAccount[324]
                              + 1)
                            save.OptionsListAccount[74] = round(save.OptionsListAccount[74]
                              + 150)
                            PlaySound("Comp_NewPet5")
                        elif this._GenINFO[146] == 4:
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 1)
                            GiveItem(
                                "GemP37", 5,
                                new StringMap()
                            )
                            PlaySound("Comp_NewPet3")
                        elif this._GenINFO[146] == 5:
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 1)
                            save.OptionsListAccount[74] = round(save.OptionsListAccount[74]
                              + 30)
                            PlaySound("Comp_NewPet1")
            if this._GenINFO[213] == 1 and this._GenINFO[212][50] == 1:
                this._GenINFO[216][0] -= 1
                if isMouseDown()
                    and IsXYmouseWithinBounds(225, 630, 16, 454) == 1
                    and this._GenINFO[218] != 1:
                    this._GenINFO[218] = -1
                    if this._UIinventory15On[68][1] == 1:
                        removeImage(this._UIinventory15[68][1])
                    clearImageUsingMask(
                        this._GenINFO[212][52],
                        getExternalImage("Circle.png"),
                        floor(getMouseX() - 247),
                        floor(getMouseY() - 37)
                    )
                    this._UIinventory15[68][1] = new BitmapWrapper(new Bitmap(this._GenINFO[212][52]))
                    attachImageToActor(this._UIinventory15[68][1], this.actor, 235, 26, 1)
                    this._UIinventory15On[68][1] = 1
                    if this._GenINFO[216][0] < 0
                        and round(floor((getMouseX() - 235) / 16) + 24 * floor((getMouseY() - 26) / 16)) not in this._GenINFO[217]
                        and DistanceEqn(getMouseX(), getMouseY(), this._GenINFO[216][1], this._GenINFO[216][2]) > 9:
                        PlaySound("aScratch")
                        this._GenINFO[216][0] = randomInt(14, 16)
                        this._GenINFO[216][1] = getMouseX()
                        this._GenINFO[216][2] = getMouseY()
                    this._GenINFO[217].push(round(floor((getMouseX() - 235) / 16)
                      + 24 * floor((getMouseY() - 26) / 16)))
                    for index in range(25):
                        if IsXYmouseWithinBounds(round(271 + 71 * (index - 5 * floor(index / 5))), round(301 + 71 * (index - 5 * floor(index / 5))), round(109 + 68 * floor(index / 5)), round(139 + 68 * floor(index / 5))) == 1
                            and this._GenINFO[212][round(25 + index)] == 0:
                            this._GenINFO[212][round(25 + index)] = 1
                            if str(this._GenINFO[212][index]) in "278":
                                PlaySound("aDing2")
                            elif str(this._GenINFO[212][index]) in "156":
                                PlaySound("aDing")
                            elif str(this._GenINFO[212][index]) in "034":
                                PlaySound("aDing3")
                this._DN1 = 0
                for s in range(25):
                    if this._GenINFO[212][round(25 + s)] == 1:
                        this._DN1 += 1
                if this._DN1 == 25:
                    this._GenINFO[212][50] = 2
                    clearImage(this._GenINFO[212][52])
                    runLater(3200, this.actor):
                        this._GenINFO[212][50] = 0
                    runLater(100, this.actor) given e:
                        this._DN3 = 0
                        this._DN4 = 1
                        for index2 in range(25):
                            if this._GenINFO[212][round(25 + index2)] == 1:
                                if this._GenINFO[212][index2] == 6:
                                    this._DN4 *= 5
                                elif this._GenINFO[212][index2] == 7:
                                    this._DN4 *= 1.5
                                elif this._GenINFO[212][index2] == 9:
                                    this._DN4 *= 2
                                elif this._GenINFO[212][index2] != 8:
                                    if this._GenINFO[212][round(max(0, index2 + -1))] == 8:
                                        s = this._DN3
                                        this._DN3 = s + (5
                                          * "5 15 25 50 150 5555".split(" ")[floor(this._GenINFO[212][index2])])
                                    else:
                                        s = this._DN3
                                        this._DN3 = s + "5 15 25 50 150 5555".split(" ")[floor(this._GenINFO[212][index2])]
                        if ceil(this._DN3 * this._DN4) >= 5555:
                            this._DN4 = 0
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 10)
                            save.OptionsListAccount[324] = round(save.OptionsListAccount[324]
                              + 5)
                            GiveItem(
                                "EquipmentNametag36", 1,
                                new StringMap()
                            )
                            PlaySound("Comp_PetWin3")
                        elif ceil(this._DN3 * this._DN4) >= 3500:
                            this._DN4 = 1
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 7)
                            save.OptionsListAccount[324] = round(save.OptionsListAccount[324]
                              + 3)
                            GiveItem(
                                "EquipmentNametag35", 1,
                                new StringMap()
                            )
                            PlaySound("Comp_PetWin2")
                        elif ceil(this._DN3 * this._DN4) >= 2000:
                            this._DN4 = 2
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 4)
                            save.OptionsListAccount[324] = round(save.OptionsListAccount[324]
                              + 2)
                            GiveItem(
                                "EquipmentNametag18", 1,
                                new StringMap()
                            )
                            PlaySound("Comp_PetWin2")
                        elif ceil(this._DN3 * this._DN4) >= 1250:
                            this._DN4 = 3
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 3)
                            save.OptionsListAccount[324] = round(save.OptionsListAccount[324]
                              + 1)
                            GiveItem(
                                "EquipmentNametag10", 1,
                                new StringMap()
                            )
                            PlaySound("Comp_NewPet5")
                        elif ceil(this._DN3 * this._DN4) >= 750:
                            this._DN4 = 4
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 2)
                            save.OptionsListAccount[75] = round(save.OptionsListAccount[75]
                              + 4000)
                            PlaySound("Comp_NewPet3")
                        else:
                            this._DN4 = 5
                            save.OptionsListAccount[310] = round(save.OptionsListAccount[310]
                              + 1)
                            save.OptionsListAccount[75] = round(save.OptionsListAccount[75]
                              + 2000)
                            PlaySound("Comp_NewPet1")
                        setYForImage(this._UIinventory15[53][3], round(131
                          + 50 * this._DN4))
                        this._UIinventory15[53][3].set_alpha(1)
                        fadeImageTo(this._UIinventory15[53][3], 0, 3, Easing.expoIn)
            (this._GenINFO[213] == 2) = this._GenINFO[213] == 3
            if this._GenINFO[264] == 0.5:
                this._DL2 = FirebaseStorage.getCompanionInfoMe()
                if null == this._DL2:
                    this._DL2 = []
                if null == this._GenINFO[265]:
                    this._GenINFO[265] = []
                if this._GenINFO[266] != round(max(0, FirebaseStorage.getMyStars())):
                    if len(this._GenINFO[265]) != len(this._DL2):
                        PlaySound("Comp_PetWin3")
                        this._GenINFO[264] = 2
                        this._GenINFO[260].ActorEvents_1._LeashSize = 1
                        this._GenINFO[260].growTo(2, 2, 1.7, Easing.elasticOut)
                        this._GenINFO[260].fadeTo(0, 9.5, Easing.expoIn)
                        runLater(10500, this.actor):
                            this._GenINFO[260].growTo(1, 1, 0, Easing.elasticOut)
                            this._GenINFO[264] = 0
                            this._GenINFO[260].ActorEvents_1._LeashSize = 0
                            this._GenINFO[260].fadeTo(1, 0.5, Easing.linear)
                    else:
                        PlaySound("aMonsDieslimeG")
                        this._GenINFO[264] = 3
                        this._GenINFO[260].ActorEvents_1._LeashSize = 2
                        this._GenINFO[260].fadeTo(0, 2.5, Easing.expoIn)
                        runLater(3500, this.actor):
                            this._GenINFO[260].growTo(1, 1, 0, Easing.elasticOut)
                            this._GenINFO[264] = 0
                            this._GenINFO[260].ActorEvents_1._LeashSize = 0
                            this._GenINFO[260].fadeTo(1, 0.5, Easing.linear)
    elif this._UIinventory15On[53][0] == 1:
        this._DN1 = "53"
        for s in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][s] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][s])
                this._UIinventory15On[floor(this._DN1)][s] = 0
        this._DN1 = "68"
        for s in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][s] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][s])
                this._UIinventory15On[floor(this._DN1)][s] = 0
        this._DN1 = "81"
        for s in range(len(this._UIinventory15On[floor(this._DN1)])):
            if this._UIinventory15On[floor(this._DN1)][s] == 1:
                removeImage(this._UIinventory15[floor(this._DN1)][s])
                this._UIinventory15On[floor(this._DN1)][s] = 0
        for s in range(len(this._GenINFO[254])):
            removeImage(this._GenINFO[254][s][0])
        this._GenINFO[254] = []
        recycleActor(this._GenINFO[260])
        if this._UIinventory15On[82] == 1:
            removeImage(this._UIinventory15[82])
            this._UIinventory15On[82] = 0
```

**Uses:** `DistanceEqn`, `GiveItem`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `PlaySound`, `addImgInst`, `anchorToScreen`, `clone`, `disableActorDrawing`, `enableActorDrawing`, `fadeTo`, `getHeight`, `growTo`, `push`, `setAnimation`, `setXCenter`, `setY`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `CustomLists`, `DummyText`, `DummyText3`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`  

### _event_GrimoireVault

**Inputs:** `graphics`, `i`, `s`

**Tables:** `GrimoireUpg[*]`, `GrimoireUpg[*][0]`, `GrimoireUpg[*][3]`, `GrimoireUpg[*][4]`, `GrimoireUpg[*][6]`, `GrimoireUpg[*][9]`, `RANDOlist[104]`, `RANDOlist[104][*]`, `UpgradeVault[*]`, `UpgradeVault[*][0]`, `UpgradeVault[*][10]`, `UpgradeVault[*][3]`, `UpgradeVault[*][6]`, `UpgradeVault[*][9]`, `UpgradeVault[62][6]`

```python
RANDOlist_entry = len(CustomLists.RANDOlist[104])
KillsLeft2Advance_entry = save.KillsLeft2Advance[floor(save.CurrentMap)][0]
if this.wrapper.enabled:
    _UIinventory15_value = this._UIinventory15[61].get_y() / Engine.SCALE
    if this._UIinventory15On[61] == 1:
        if this._GenINFO[172] == 0
            and Trigg("sin", 0, 3) < 0
            and (save.UpgVault[0] == 0 or save.UpgVault[0] < 75 and save.Money > 7 * Summoning("VaultUpgCost", 0, 0))
            and save.MenuType2 != 72:
            this._GenINFO[172] = 1
            setFilterForImage(
                this._UIinventory15[61],
                createBrightnessFilter(50)
            )
            this._UIinventory15[61].set_rotation(30)
            spinImageTo(this._UIinventory15[61], 0, 0.8, Easing.elasticOut)
        elif this._GenINFO[172] == 1 and Trigg("sin", 0, 3) > 0:
            this._GenINFO[172] = 0
            clearFiltersForImage(this._UIinventory15[61])
        if this._UIinventory15On[62] == 1:
            if this._GenINFO[174] == 0 and Trigg("sin", 0.5, 1) < 0:
                this._GenINFO[174] = 1
                this._UIinventory15[62].set_rotation(30)
                spinImageTo(this._UIinventory15[62], 0, 1.7, Easing.elasticOut)
            elif this._GenINFO[174] == 1 and Trigg("sin", 0.5, 1) > 0:
                this._GenINFO[174] = 0
        elif this._UIinventory15On[62] == 2:
            if save.MenuType2 != 104:
                this._UIinventory15[62].set_rotation(12 * Trigg("sin", 0.5, 0.8))
            elif this._UIinventory15[62].get_rotation() != 0:
                AdjustImgInst("width", this._UIinventory15[62], 50)
                AdjustImgInst("height", this._UIinventory15[62], 50)
                GrowImgInstREAL(this._UIinventory15[62], 100, 100, 1.5, "Bounce Out")
                this._UIinventory15[62].set_rotation(0)
        if save.PixelHelperActor[3].ActorEvents_201._UIinventoryOn4[21] == 1:
            setYForImage(this._UIinventory15[61], 68)
            if this._UIinventory15On[62] == 1:
                setYForImage(this._UIinventory15[62], 143)
        else:
            setYForImage(this._UIinventory15[61], 5)
            if this._UIinventory15On[62] == 1:
                setYForImage(this._UIinventory15[62], 80)
        if MovementBlocker() == 1:
            if IsXYmouseWithinBounds(9, 65, _UIinventory15_value - 22, _UIinventory15_value + 20) == 1:
                if this._GenINFO[169] == 0:
                    this._GenINFO[169] = 1
                    GrowImgInstREAL(this._UIinventory15[61], 112, 112, 0.35, "Strong Out")
            elif this._GenINFO[169] == 1:
                this._GenINFO[169] = 0
                GrowImgInstREAL(this._UIinventory15[61], 100, 100, 0.35, "Strong Out")
        if save.OptionsListAccount[368] == 0
            and this._GenINFO[224] == 1
            and save.MenuType2 == 0
            and save.MenuType == 0:
            graphics.setFont(getFont(101))
            graphics.drawString("H", 510, 313)
            if isMouseDown() and IsXYmouseWithinBounds(668, 754, 400, 445) == 1:
                save.BlockMovement = 1
                save.OptionsListAccount[368] = 1
    if "Tutorial" not in getCurrentSceneName()
        and save.CurrentMap % 50 != 0
        and save.CurrentMap != 27
        and save.CurrentMap != 42
        and save.CurrentMap != 73
        and "BOSS" not in getCurrentSceneName()
        and "boss" not in getCurrentSceneName()
        and "Mining" not in getCurrentSceneName()
        and "zFishing" not in getCurrentSceneName()
        and (KillsLeft2Advance_entry > 0 or this._GenINFO[170] == 1)
        and save.MenuType2 != 99
        and save.MenuType2 != 63
        and save.MenuType2 != 64
        and save.MenuType2 != 65
        and save.MenuType2 != 87:
        this._DN4 = if this._UIinventory15On[61] == 1 then _UIinventory15_value else -15
        setDrawingLayerToActorLayer(save.PixelHelperActor[12])
        graphics.setFont(getFont(650))
        graphics.drawString("纳", 2, round(this._DN4 + 25))
        this._GenINFO[170] = 1
        if KillsLeft2Advance_entry > 0:
            this._DT1 = str(CommaNotation(KillsLeft2Advance_entry))
            if KillsLeft2Advance_entry > 1000000000:
                this._DT1 = CommaNotation(KillsLeft2Advance_entry / 1000000) + "M"
            elif KillsLeft2Advance_entry > 10000000:
                this._DT1 = CommaNotation(KillsLeft2Advance_entry / 1000) + "K"
            graphics.setFont(getFont(259))
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 78:
                getFont(259).set_letterSpacing(-1)
        else:
            this._DT1 = "OPEN"
            graphics.setFont(getFont(652))
        graphics.drawString(this._DT1, 26, round(this._DN4 + 28))
        getFont(259).set_letterSpacing(0)
        setDrawingLayerToSceneLayer()
        if save.OptionsListAccount[339] == 0:
            graphics.setFont(getFont(101))
            graphics.drawString("!", 55, max(0, round(this._DN4 + -1)))
            if isMouseDown()
                and IsXYmouseWithinBounds(128, 263, _UIinventory15_value, _UIinventory15_value + 93) == 1:
                save.BlockMovement = 1
                save.OptionsListAccount[339] = 1
    elif save.CharacterClass == 16
        and RoyalG("HasOutpost", save.CurrentMap, 0) == 1
        and floor(save.CurrentMap / 50) < RoyalG("MapWorldsUnlocked", 0, 0)
        and len(save.RoyalMaps[floor(save.CurrentMap)]) < 2
        and save.RoyalG[2][58] >= 1:
        this._DN4 = RoyalG("OutpostKillsReq", save.CurrentMap, 0)
          - save.RoyalMaps[floor(save.CurrentMap)][0]
        this._DT1 = if this._DN4 > 10000000
            then str(NotateNumber(this._DN4, "Big"))
            else str(CommaNotation(this._DN4))
        setDrawingLayerToActorLayer(save.PixelHelperActor[12])
        if this._DN4 <= 0:
            graphics.setFont(getFont(784))
            graphics.drawString(",", 4, 4)
            if isMouseDown()
                and IsXYmouseWithinBounds(0, 188, 0, 41) == 1
                and not isTransitioning():
                ActionBlock(
                    "MakeOutpost_RG", "nah",
                    save.CurrentMap, 0
                )
                r = 0
                s = 0
                i = 0
                if null == r:
                    r = 0
                if null == s:
                    s = 0
                if null == i:
                    i = 0
                temp = createFadeOut(2, i << 16 | s << 8 | r)
                r = 0
                s = 0
                i = 0
                if null == s:
                    s = 0
                if null == i:
                    i = 0
                reloadCurrentScene(
                    temp,
                    createFadeIn(1, i << 16 | s << 8 | r)
                )
        else:
            graphics.setFont(getFont(650))
            graphics.drawString("纳", 2, 10)
            graphics.setFont(getFont(259))
            if graphics.font.getTextWidth(this._DT1) / Engine.SCALE > 78:
                getFont(259).set_letterSpacing(-1)
            graphics.drawString(this._DT1, 26, 13)
            getFont(259).set_letterSpacing(0)
        setDrawingLayerToSceneLayer()
    if save.MenuType2 == 72:
        if save.UpgVault[61] >= 1
            and save.UpgVault[62] < 1
            and Summoning("VaultUpgTotal", 0, 0) >= CustomLists.UpgradeVault[62][6]:
            graphics.setFont(getFont(734))
            graphics.drawString(
                "=", 821, -13 * max(0, Trigg("sin", 0, 3))
                + -5 * max(0, -1 * Trigg("sin", 0, 3)) + 230
            )
        this._DN2 = save.Money
        r = organizeCoinTXT(this._DN2)
        save.DummyList = r
        temp = len(save.DummyList[0])
        for s in range(temp):
            graphics.setFont(getFont(33))
            graphics.drawString(
                str(save.DummyList[0][s]),
                round(
                    235
                    + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                    * (len(save.DummyList[0]) / 2 - (s + 1))
                ), 23
            )
            graphics.drawString(
                str(save.DummyList[1][s]),
                round(
                    245
                    + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                    * (len(save.DummyList[0]) / 2 - (s + 1))
                ), 40
            )
        graphics.setFont(getFont(650))
        graphics.drawString("啦", 789, round(this._GenINFO[159] - -58))
        if Summoning("VaultUpgUNLOCKED", 0, 0) != this._GenINFO[168]:
            this._GenINFO[161] = -1
        this._GenINFO[168] = Summoning("VaultUpgUNLOCKED", 0, 0)
        for s in range(6):
            this._DRI = s
            if s + this._GenINFO[160] < this._GenINFO[168]:
                this._DN4 = round(s + this._GenINFO[160])
                if save.UpgVault[32] >= 1
                    and this._DN4 < 32
                    and this._DN4 != 32
                    and this._DN4 != 1
                    and this._DN4 != 6
                    and this._DN4 != 7
                    and this._DN4 != 8
                    and this._DN4 != 9
                    and this._DN4 != 13:
                    graphics.setFont(getFont(101))
                    graphics.drawString("A", 166, round(59 + 66 * s))
                elif save.UpgVault[61] >= 1
                    and this._DN4 < 61
                    and (this._DN4 in (34, 35, 37, 38, 39, 41, 45, 46, 47, 48, 50, 54, 55, 56, 58, 59, 60)):
                    graphics.setFont(getFont(101))
                    graphics.drawString("B", 166, round(59 + 66 * s))
                elif save.UpgVault[89] >= 1
                    and this._DN4 >= 62
                    and this._DN4 < 89
                    and this._DN4 != 64
                    and this._DN4 != 70
                    and this._DN4 != 73
                    and this._DN4 != 74
                    and this._DN4 != 76
                    and this._DN4 != 79
                    and this._DN4 != 85
                    and this._DN4 != 86
                    and this._DN4 != 88:
                    graphics.setFont(getFont(101))
                    graphics.drawString("g", 166, round(59 + 66 * s))
                this._DL2 = CustomLists.UpgradeVault[round(s + this._GenINFO[160])]
                graphics.setFont(getFont(472))
                this._DT1 = str(this._DL2[0])
                if round(s + this._GenINFO[160]) == 17:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$", "temp-temp"
                        + NotateNumber(
                            save.OptionsListAccount[340], "Big"
                        ) + "_ores_mined"
                    )
                elif round(s + this._GenINFO[160]) == 35:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$", "temp-temp"
                        + NotateNumber(
                            save.OptionsListAccount[345], "Big"
                        ) + "_fish_caught"
                    )
                elif round(s + this._GenINFO[160]) == 41:
                    this._DT1 = StringTools.replace(
                        this._DT1, "$", "temp-temp"
                        + NotateNumber(
                            save.OptionsListAccount[346], "Big"
                        ) + "_bugs_caught"
                    )
                graphics.drawString(this._DT1, 225, round(67 + 66 * s))
                graphics.setFont(getFont(109))
                this._DT1 = str(this._DL2[9])
                this._DT1 = StringTools.replace(
                    this._DT1, "^",
                    str(CommaNotation(Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0)
                      * getLOG(save.OptionsListAccount[340])))
                )
                this._DT1 = StringTools.replace(this._DT1, "$", str(round(10000
                  * (1 - 1 / (1 + Summoning("VaultUpgBonus", 13, 0) / 100)))
                  / 100))
                if Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0) < 1000000000:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(CommaNotation(Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0)))
                    )
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        StringTools.replace(
                            str(NotateNumber(1 + Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0)
                              / 100, "MultiplierInfo")), "#", ""
                        )
                    )
                else:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0), "Big"))
                    )
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        str(NotateNumber(1 + Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0)
                          / 100, "Big"))
                    )
                if "temp" == this._DL2[10]:
                    graphics.drawString(this._DT1, 223, round(95 + 66 * s))
                else:
                    graphics.drawString(this._DT1, 223, round(87 + 66 * s))
                    this._DL1 = ["14", "20", "27", "31"]
                    this._DT2 = str(this._DL2[10])
                    if "~" in str(this._DL2[10]):
                        graphics.setFont(getFont(223))
                    if ArbitraryCode("MonsterCash") > 10000000000000000:
                        this._DT2 = StringTools.replace(
                            this._DT2, "~",
                            StringTools.replace(
                                str(NotateNumber(ArbitraryCode("MonsterCash"), "Big")), "#", ""
                            )
                        )
                    elif ArbitraryCode("MonsterCash") > 10000000000:
                        this._DT2 = StringTools.replace(this._DT2, "~", StringTools.replace(floor(ArbitraryCode("MonsterCash")
                          / 100000000) / 10 + "B", "#", ""))
                    elif ArbitraryCode("MonsterCash") > 10000000:
                        this._DT2 = StringTools.replace(this._DT2, "~", StringTools.replace(floor(ArbitraryCode("MonsterCash")
                          / 100000) / 10 + "M", "#", ""))
                    else:
                        this._DT2 = StringTools.replace(
                            this._DT2, "~",
                            StringTools.replace(
                                str(NotateNumber(ArbitraryCode("MonsterCash"), "MultiplierInfo")), "#", ""
                            )
                        )
                    if save.OptionsListAccount[338] < RANDOlist_entry:
                        temp = this._DT2
                        r = save.MonsterDefinitionsGET
                        this._DT2 = StringTools.replace(
                            temp, "&",
                            str(r[str(CustomLists.RANDOlist[104][floor(save.OptionsListAccount[338])])].Name)
                        )
                    else:
                        this._DT2 = StringTools.replace(this._DT2, "&", "All_Done!")
                    if str(round(s + this._GenINFO[160])) in this._DL1:
                        if Summoning("VaultKillzTotal", this._DL1.indexOf(str(round(s + this._GenINFO[160]))), 0) < 100000000:
                            this._DT2 = StringTools.replace(
                                this._DT2, "$", "Current_Kills:"
                                + CommaNotation(Summoning("VaultKillzTotal", this._DL1.indexOf(str(round(s + this._GenINFO[160]))), 0))
                                  + "______Total_Bonus:+"
                                + round(
                                    Summoning("VaultUpgBonus", round(s
                                      + this._GenINFO[160]), 0)
                                    * Summoning("VaultKillzTotal", 4
                                      + this._DL1.indexOf(str(round(s + this._GenINFO[160]))), 0)
                                )
                            )
                        else:
                            this._DT2 = StringTools.replace(
                                this._DT2, "$", "Current_Kills:"
                                + CommaNotation(
                                    Summoning("VaultKillzTotal", this._DL1.indexOf(str(round(s + this._GenINFO[160]))), 0)
                                      / 1000000
                                ) + "million______Total_Bonus:+"
                                + round(
                                    Summoning("VaultUpgBonus", round(s
                                      + this._GenINFO[160]), 0)
                                    * Summoning("VaultKillzTotal", 4
                                      + this._DL1.indexOf(str(round(s + this._GenINFO[160]))), 0)
                                )
                            )
                    this._GenINFO[160]
                    if round(s + this._GenINFO[160]) == 15:
                        this._DT2 = StringTools.replace(
                            this._DT2, "$",
                            str(round(save.OptionsListAccount[338]
                              * Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0)))
                        )
                    if round(s + this._GenINFO[160]) == 34:
                        this._DT2 = StringTools.replace(
                            this._DT2, "$",
                            str(round(Summoning("VaultKillzTotal", 8, 0)
                              * Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0)))
                        )
                    if round(s + this._GenINFO[160]) == 35:
                        this._DT2 = StringTools.replace(
                            this._DT2, "$",
                            str(CommaNotation(Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0)
                              * getLOG(save.OptionsListAccount[345])))
                        )
                    if round(s + this._GenINFO[160]) == 37:
                        this._DT2 = StringTools.replace(
                            this._DT2, "$",
                            str(CommaNotation(Summoning("VaultKillzTotal", 9, 0)
                              * Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0)))
                        )
                    if round(s + this._GenINFO[160]) == 41:
                        this._DT2 = StringTools.replace(
                            this._DT2, "$",
                            str(CommaNotation(Summoning("VaultUpgBonus", round(s + this._GenINFO[160]), 0)
                              * getLOG(save.OptionsListAccount[346])))
                        )
                    if round(s + this._GenINFO[160]) == 48:
                        if Summoning("VaultKillzTotal", 10, 0) < 100000000:
                            this._DT2 = StringTools.replace(
                                this._DT2, "$", "Current_Kills:"
                                + CommaNotation(Summoning("VaultKillzTotal", 10, 0))
                                  + "______Total_Bonus:+"
                                + round(
                                    Summoning("VaultUpgBonus", 48, 0)
                                    * Summoning("VaultKillzTotal", 11, 0)
                                )
                            )
                        else:
                            this._DT2 = StringTools.replace(
                                this._DT2, "$", "Current_Kills:"
                                + CommaNotation(
                                    Summoning("VaultKillzTotal", 10, 0) / 1000000
                                ) + "million___Total:+"
                                + round(
                                    Summoning("VaultUpgBonus", 48, 0)
                                    * Summoning("VaultKillzTotal", 11, 0)
                                )
                            )
                    if round(s + this._GenINFO[160]) == 70:
                        this._DT2 = StringTools.replace(
                            this._DT2, "$",
                            str(CommaNotation(Summoning("VaultUpgBonus", 70, 0)
                              * Stuff2("CardsCollected", 0, 0)))
                        )
                    graphics.drawString(this._DT2, 223, round(102 + 66 * s))
                this._DN3 = 0
                graphics.setFont(getFont(472))
                this._DN1 = save.UpgVault[round(s + this._GenINFO[160])]
                if this._DN1 >= Summoning("VaultUpgMaxLV", round(s + this._GenINFO[160]), 0):
                    graphics.setFont(getFont(324))
                    this._DT1 = "Lv@" + this._DN1 + "_MAX"
                    this._DN3 = 2
                else:
                    this._DT1 = "Lv@" + this._DN1
                graphics.drawString(
                    this._DT1,
                    round(729 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(62
                      + this._DN3 + 66 * s)
                )
                if this._DN3 == 0:
                    graphics.setFont(getFont(650))
                    graphics.drawString("焕", 537, round(71 + this._DN3 + 66 * s))
                    this._DN1 = save.Money
                    this._DN2 = Summoning("VaultUpgCost", round(s
                      + this._GenINFO[160]), 0)
                    save.DummyList = organizeCoinTXT(this._DN2)
                    for index in range(len(save.DummyList[0])):
                        graphics.setFont(getFont(33))
                        graphics.drawString(
                            str(save.DummyList[0][index]),
                            round(605 + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                              * (len(save.DummyList[0]) / 2 - (index + 1))), round(84
                              + 66 * this._DRI)
                        )
                        if this._DN1 < this._DN2:
                            graphics.setFont(getFont(74))
                        graphics.drawString(
                            str(save.DummyList[1][index]),
                            round(615 + (30 - 4 * floor(len(save.DummyList[0]) / 5))
                              * (len(save.DummyList[0]) / 2 - (index + 1))), round(101
                              + 66 * this._DRI)
                        )
                graphics.setFont(getFont(650))
                if this._DN1 < this._DN2
                    or isMouseDown()
                    and IsXYmouseWithinBounds(677, 777, round(77 + 66 * s), round(117 + 66 * s)) == 1:
                    this._DT1 = "艇"
                    if isMouseDown()
                        and IsXYmouseWithinBounds(677, 777, round(77 + 66 * s), round(117 + 66 * s)) == 1:
                        this._GenINFO[165] -= 1.5
                    if this._DN1 >= this._DN2
                        and this._GenINFO[165] < 0
                        and save.UpgVault[round(s + this._GenINFO[160])] < Summoning("VaultUpgMaxLV", round(s + this._GenINFO[160]), 0):
                        temp = Engine.engine
                        save.Money -= Summoning("VaultUpgCost", round(s
                          + this._GenINFO[160]), 0)
                        save.UpgVault[round(s + this._GenINFO[160])] = round(save.UpgVault[round(s
                          + this._GenINFO[160])]
                          + 1)
                        if save.OptionsListAccount[floor(330 + CustomLists.UpgradeVault[round(s + this._GenINFO[160])][3])] < 0.1:
                            save.OptionsListAccount[floor(330
                              + CustomLists.UpgradeVault[round(s
                              + this._GenINFO[160])][3])] = 0.1
                        r = cache.DNSM
                        if cache.DNSM.VaultTotLV is set:
                            temp = cache.DNSM
                            if cache.DNSM.VaultTotLV is set:
                                delete_.VaultTotLV
                        this._GenINFO[164] = round(max(5, this._GenINFO[164] / 1.35))
                        this._GenINFO[165] = this._GenINFO[164]
                        PlaySound("aDing3")
                        AdjustImgInst("width", this._UIinventory15[59][s], 130)
                        AdjustImgInst("height", this._UIinventory15[59][s], 77)
                        GrowImgInstREAL(this._UIinventory15[59][s], 100, 100, 0.9, "Bounce Out")
                        this._DRI = s
                        save.DummyPixelType = 10
                        save.DummyNumber = -5 + randomInt(-13, 12)
                        createRecycledActor(
                            getActorType(38), 191
                              + randomInt(-15, 15), 85
                              + 66 * this._DRI + randomInt(-15, 15), 0
                        )
                        save.DummyPixelType = 10
                        save.DummyNumber = -5 + randomInt(-13, 12)
                        createRecycledActor(
                            getActorType(38), 191
                              + randomInt(-15, 15), 85
                              + 66 * this._DRI + randomInt(-15, 15), 0
                        )
                        save.DummyPixelType = 10
                        temp = Engine.engine
                        save.DummyNumber = -5 + randomInt(-13, 12)
                        createRecycledActor(
                            getActorType(38), 191
                              + randomInt(-15, 15), 85
                              + 66 * this._DRI + randomInt(-15, 15), 0
                        )
                        if save.QuestComplete.Scripticus8 == 0:
                            save.QuestStatus.Scripticus8[2] = Summoning("VaultUpgTotal", 0, 0)
                else:
                    this._DT1 = "艘"
                if save.UpgVault[round(s + this._GenINFO[160])] >= Summoning("VaultUpgMaxLV", round(s + this._GenINFO[160]), 0):
                    this._DT1 = "艇"
                graphics.drawString(this._DT1, 680, round(77 + 66 * s))
                if round(s + this._GenINFO[160]) == 19:
                    graphics.setFont(getFont(558))
                    if FirebaseStorage.getFreeCompanionRemainingTime(1000 * save.TimeAway.GlobalTime) < 1:
                        graphics.drawString(
                            "M", 363,
                            round(60 + 3 * Trigg("sin", 0, 1.9) + 66 * s)
                        )
                    else:
                        graphics.drawString("O", 383, round(68 + 66 * s))
                    graphics.drawString("N", 389, round(84 + 66 * s))
                if round(s + this._GenINFO[160]) == 73:
                    graphics.setFont(getFont(558))
                    graphics.drawString("r", 383, round(68 + 66 * s))
            else:
                graphics.setFont(getFont(472))
                this._DN1 = CustomLists.UpgradeVault[round(s + this._GenINFO[160])][6]
                  - Summoning("VaultUpgTotal", 0, 0)
                this._DT1 = if this._DN1 == 1 then "Just_"
                  + this._DN1 + "_more_upgrade_needed!" else "Upgrade_"
                  + this._DN1 + "_more_bonuses_to_unlock_this..."
                graphics.drawString(
                    this._DT1,
                    round(475 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(82
                      + 66 * s)
                )
        this._DT1 = "none"
        graphics.setFont(getFont(109))
        if this._GenINFO[166] == 1:
            this._DT1 = "These_talent_points_are_just_for_the_1st_Tab."
        if this._GenINFO[166] == 4:
            if save.CharacterClass < 6:
                this._DT1 = "As_a_Beginner_you..._wait,_why_are_you_a_beginner?_Go_get_a_class!"
            elif save.CharacterClass < 18:
                this._DT1 = "As_a_Warrior,_you_get_most_of_your_Accuracy_from_the_WIS_stat!"
            elif save.CharacterClass < 30:
                this._DT1 = "As_an_Archer,_you_get_most_of_your_Accuracy_from_the_STR_stat!"
            else:
                this._DT1 = "As_a_Mage,_you_get_most_of_your_Accuracy_from_the_AGI_stat!"
        if this._GenINFO[166] == 6:
            this._DT1 = "These_talent_points_are_just_for_the_2nd_Tab."
        elif this._GenINFO[166] == 10:
            this._DT1 = "You_can_actually_craft_from_ANYWHERE!_Open_your_Codex,_go_to_Quik_Ref_tab,_then_click_Anvil!_Boom!"
        if this._GenINFO[166] == 11:
            this._DT1 = "Seriously,_craft_the_Max_Carry_Bags_at_the_anvil_whenever_you_can!_Being_able_to_carry_1000s_of_items_in_each_slot_is_baller!"
        if this._GenINFO[166] == 12:
            this._DT1 = "Create_more_characters_at_the_Main_Menu!_Open_MENU\\SWAP_PLAYERS\\_PLAYER_MENU_in_the_top_left_corner!_Ez_Pz!"
        if this._GenINFO[166] == 14
            or this._GenINFO[166] == 20
            or this._GenINFO[166] == 27:
            this._DT1 = "POW_10_means_Power_of_10._So_you_get_more_bonus_at_100,_1000,_and_so_on!_ALSO,_this_counts_kills_from_ALL_your_players!"
        elif this._GenINFO[166] == 17:
            this._DT1 = "This_bonus_INCREASES_for_every_ore_you_mine!_It_also_counts_ores_mined_from_any_player,_so_go_make_a_2nd_player!"
        if this._GenINFO[166] == 21:
            this._DT1 = "Orion_the_Owl_can_be_found_in_the_SECRET_portal_on_the_Bored_Beans_map!_Ok,_it's_not_really_a_secret,_but_like_whatever..."
        if this._GenINFO[166] == 19:
            this._DT1 = "He_a_happy_boi!"
        if this._GenINFO[166] == 15:
            this._DT1 = "A_Knockout,_or_KO,_is_when_you_kill_the_target_monster_in_a_single_hit_using_your_bare_hands,_no_weapon_equipped!"
        if this._GenINFO[166] == 24:
            this._DT1 = "Click_the_PRODUCE_tab_at_the_anvil,_it_will_flash_if_you_haven't_found_it_yet!"
        if this._GenINFO[166] == 31:
            this._DT1 = "Can't_find_poops?__The_sewer_entrance_is_literally_where_you_started_the_game!"
        if this._GenINFO[166] == 34:
            this._DT1 = "Talk_to_Grasslands_Gary_in_World_1_town,_then_UNLOCKS_in_the_top_right._Spend_trophies_from_completing_tasks_to_get_new_Anvil_Recipes!"
        elif this._GenINFO[166] == 35:
            this._DT1 = "You_don't_know_how_to_fish?_World_2_my_friend,_left_of_town_can't_miss_it!"
        elif this._GenINFO[166] == 37:
            this._DT1 = "This_bonus_only_counts_the_first_100_Levels_of_each_bubble._Sorry_endgamers,_those_big_ahh_bubbles_you_got_dont_count!"
        elif this._GenINFO[166] == 42:
            this._DT1 = "Find_vials_in_the_3rd_tab_at_the_top_of_ALCHEMY!"
        elif this._GenINFO[166] == 44:
            this._DT1 = "These_are_the_first_of_MANY_cards_you_will_turn_passive!_You'll_find_more_ways_in_the_RIFT_in_World_4!"
        elif this._GenINFO[166] == 45:
            this._DT1 = "Poppy_the_Kangaroo_Mouse_is_over_at_the_SECRET_oasis,_buy_the_Map_from_the_bottom_of_the_World_2_town_shop_to_go_find_them!!!"
        elif this._GenINFO[166] == 48:
            this._DT1 = "Construction_is_a_World_3_feature._Sheepies_are_also_World_3._Just_tellin'_ya_incase_you're_still_in_World_2!"
        elif this._GenINFO[166] == 49:
            this._DT1 = "This_star_talent_tracks_how_many_different_quests_you've_done_on_ANY_player._No_need_to_do_the_same_quest_twice!!!"
        elif this._GenINFO[166] == 50:
            this._DT1 = "These_will_become_a_LOT_easier_to_collect_after_building_the_Automation_Arm_in_Construction!_A_LOT_less_running_around!"
        elif this._GenINFO[166] == 75:
            this._DT1 = "Captains_gain_EXP_at_the_end_of_each_sailing_voyage,_based_on_how_far_the_trip_was._Leveling_them_up_increases_their_bonuses,_as_shown_in_the_CREW_tab."
        elif this._GenINFO[166] == 76:
            this._DT1 = "Divinity_Blessings_are_the_passive,_permanent_upgrades_that_each_Divinity_has._You'll_see_them_underneath_the_MINOR_bonus_description_of_each_Divinity."
        elif this._GenINFO[166] == 78:
            this._DT1 = "Crop_Evo_chance_is_the_chance_that_a_crop_evolves_to_the_next_type._You_want_this_to_happen_so_you_can_collect_more_and_more_crop_types,_for_bigger_bonuses!"
        elif this._GenINFO[166] == 79:
            this._DT1 = "The_Crop_Depot_bonuses_can_be_found_by_clicking_on_the_Scientist_Blobulyte._He's_the_one_with_the_giant_pencil,_left_of_the_Farmer's_Market!"
        elif this._GenINFO[166] == 83:
            this._DT1 = "You_can_find_the_Summoning_Upgrades_by_clicking_on_the_floating_White_Stone._It's_on_the_left_side_of_the_World_6_town_map!"
        elif this._GenINFO[166] == 85:
            this._DT1 = "Get_Magic_Beans_by_buying_the_'Crop_Transfer_Ticket'_from_W6_Town_Shop,_and_dropping_it_on_Legumulyte_found_in_the_Mama_Troll_map_deep_in_the_Bamboo_Forest_of_World_6!"
        elif this._GenINFO[166] == 999:
            this._DT1 = "filler"
        if "none" != this._DT1:
            this._DL1 = []
            this._DL1.push(103)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for index2 in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index2]),
                    round(70 - graphics.font.getTextWidth(str(this._DL2[index2]))
                      / Engine.SCALE / 2), round(165
                      + 17 * index2)
                )
    if save.MenuType2 == 71:
        this._DL1 = ["船", "般", "航", "舞"]
        this._DL2 = ["259", "354", "651", "747"]
        for s in range(4): # walks save.OptionsListAccount[330..333]
            if save.OptionsListAccount[round(330 + s)] >= 0.0001:
                graphics.setFont(getFont(555))
                this._DT1 = str(NotateNumber(save.OptionsListAccount[round(330
                  + s)], "Big"))
                if save.OptionsListAccount[round(330 + s)] < 100000:
                    this._DT1 = str(CommaNotation(floor(save.OptionsListAccount[round(330 + s)])))
                this._DN1 = this._DL2[s] - (graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE + 22) / 2
                graphics.drawString(this._DT1, round(this._DN1 + 24), 23)
                graphics.setFont(getFont(650))
                graphics.drawString(str(this._DL1[s]), round(this._DN1), 18)
        graphics.setFont(getFont(650))
        graphics.drawString("艾", 805, round(this._GenINFO[149] - -48))
        if Summoning("GrimoireUpgUNLOCKED", 0, 0) != this._GenINFO[158]:
            this._GenINFO[151] = -1
        this._GenINFO[158] = Summoning("GrimoireUpgUNLOCKED", 0, 0)
        i = 0
        while i < 8:
            s = i
            i += 1
            if s + this._GenINFO[150] < this._GenINFO[158]:
                GrimoireUpg_entry = CustomLists.GrimoireUpg[round(s
                  + this._GenINFO[150])][3]
                if save.Grimoire[36] >= 1
                    and round(s + this._GenINFO[150]) != 9
                    and round(s + this._GenINFO[150]) != 11
                    and round(s + this._GenINFO[150]) != 26
                    and round(s + this._GenINFO[150]) != 36
                    and round(s + this._GenINFO[150]) != 39
                    and round(s + this._GenINFO[150]) != 17
                    and round(s + this._GenINFO[150]) != 32
                    and round(s + this._GenINFO[150]) != 45:
                    graphics.setFont(getFont(101))
                    graphics.drawString("G", 210, round(53 + 51 * s))
                this._DL2 = CustomLists.GrimoireUpg[round(s + this._GenINFO[150])]
                graphics.setFont(getFont(472))
                this._DT1 = str(this._DL2[0])
                if round(s + this._GenINFO[150]) == 13:
                    this._DT1 = StringTools.replace(this._DT1, "#", round(save.OptionsListAccount[334 = Grimoire KO target count])
                      + ('_Stacks_"_Total:temp+'
                      + CommaNotation(floor(save.OptionsListAccount[334 = Grimoire KO target count] * Summoning("GrimoireUpgBonus", round(s + this._GenINFO[150]), 0)))
                      + "%_DMG"))
                elif round(s + this._GenINFO[150]) == 21:
                    this._DT1 = StringTools.replace(this._DT1, "#", round(save.OptionsListAccount[335 = Grimoire elimination target count])
                      + ('_Stacks_"_Total:temp+'
                      + CommaNotation(floor(save.OptionsListAccount[335 = Grimoire elimination target count] * Summoning("GrimoireUpgBonus", round(s + this._GenINFO[150]), 0)))
                      + "%_DMG"))
                elif round(s + this._GenINFO[150]) == 31:
                    this._DT1 = StringTools.replace(this._DT1, "#", round(save.OptionsListAccount[336 = Grimoire annihilation target count])
                      + ('_Stacks_"_Total:temp+'
                      + CommaNotation(floor(save.OptionsListAccount[336 = Grimoire annihilation target count] * Summoning("GrimoireUpgBonus", round(s + this._GenINFO[150]), 0)))
                      + "%_DMG"))
                graphics.drawString(this._DT1, 259, round(60 + 51 * s))
                graphics.setFont(getFont(109))
                this._DT1 = str(this._DL2[9])
                if Summoning("GrimoireUpgBonus", round(s + this._GenINFO[150]), 0) < 1000000000:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(CommaNotation(Summoning("GrimoireUpgBonus", round(s + this._GenINFO[150]), 0)))
                    )
                    if Summoning("GrimoireUpgBonus", round(s + this._GenINFO[150]), 0) < 1000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "}",
                            StringTools.replace(
                                str(NotateNumber(1 + Summoning("GrimoireUpgBonus", round(s + this._GenINFO[150]), 0)
                                  / 100, "MultiplierInfo")), "#", ""
                            )
                        )
                    else:
                        this._DT1 = StringTools.replace(
                            this._DT1, "}",
                            str(CommaNotation(floor(1
                              + Summoning("GrimoireUpgBonus", round(s + this._GenINFO[150]), 0)
                              / 100)))
                        )
                else:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Summoning("GrimoireUpgBonus", round(s + this._GenINFO[150]), 0), "Big"))
                    )
                    this._DT1 = StringTools.replace(
                        this._DT1, "}",
                        str(NotateNumber(1 + Summoning("GrimoireUpgBonus", round(s + this._GenINFO[150]), 0)
                          / 100, "Big"))
                    )
                if round(s + this._GenINFO[150]) == 13:
                    if save.OptionsListAccount[334 = Grimoire KO target count] < RANDOlist_entry:
                        temp = this._DT1
                        r = save.MonsterDefinitionsGET
                        this._DT1 = StringTools.replace(
                            temp, "$",
                            str(r[str(CustomLists.RANDOlist[104][floor(save.OptionsListAccount[334 = Grimoire KO target count])])].Name)
                        )
                    else:
                        this._DT1 = StringTools.replace(this._DT1, "$", "All_Done!")
                elif round(s + this._GenINFO[150]) == 21:
                    if save.OptionsListAccount[335 = Grimoire elimination target count] < RANDOlist_entry:
                        temp = this._DT1
                        r = save.MonsterDefinitionsGET
                        this._DT1 = StringTools.replace(
                            temp, "$",
                            str(r[str(CustomLists.RANDOlist[104][floor(save.OptionsListAccount[335 = Grimoire elimination target count])])].Name)
                        )
                    else:
                        this._DT1 = StringTools.replace(this._DT1, "$", "All_Done!")
                elif round(s + this._GenINFO[150]) == 31:
                    if save.OptionsListAccount[336 = Grimoire annihilation target count] < RANDOlist_entry:
                        temp = this._DT1
                        r = save.MonsterDefinitionsGET
                        this._DT1 = StringTools.replace(
                            temp, "$",
                            str(r[str(CustomLists.RANDOlist[104][floor(save.OptionsListAccount[336 = Grimoire annihilation target count])])].Name)
                        )
                    else:
                        this._DT1 = StringTools.replace(this._DT1, "$", "All_Done!")
                graphics.drawString(this._DT1, 259, round(82 + 51 * s))
                this._DN3 = 0
                graphics.setFont(getFont(472))
                this._DN1 = save.Grimoire[round(s + this._GenINFO[150])]
                if this._DL2[4] < 999:
                    if this._DN1 >= this._DL2[4]:
                        graphics.setFont(getFont(324))
                        this._DT1 = "MAX_LV"
                        this._DN3 = 11
                    else:
                        this._DT1 = "Lv@" + this._DN1 + "/" + this._DL2[4]
                else:
                    this._DT1 = "Lv@" + this._DN1
                graphics.drawString(
                    this._DT1,
                    round(641 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(59
                      + this._DN3 + 51 * s)
                )
                if this._DN3 == 0:
                    this._DN1 = save.OptionsListAccount[round(330 + GrimoireUpg_entry)]
                    this._DN2 = Summoning("GrimoireUpgCost", round(s
                      + this._GenINFO[150]), 0)
                    graphics.setFont(getFont(109))
                    if this._DN1 < this._DN2:
                        graphics.setFont(getFont(315))
                    this._DT1 = NotateNumber(this._DN1, "Big")
                      + ("/" + NotateNumber(this._DN2, "Big"))
                    this._DN3 = 636 - (graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE + 22) / 2
                    graphics.drawString(this._DT1, round(this._DN3
                      + 22), round(81 + 51 * s))
                    graphics.setFont(getFont(650))
                    graphics.drawString(str(this._DL1[floor(this._DL2[3])]), round(this._DN3
                      - 2), round(74 + 51 * s))
                graphics.setFont(getFont(650))
                if this._DN1 < this._DN2
                    or isMouseDown()
                    and IsXYmouseWithinBounds(696, 780, round(56 + 51 * s), round(93 + 51 * s)) == 1:
                    this._DT1 = "艇"
                    if isMouseDown()
                        and IsXYmouseWithinBounds(696, 780, round(56 + 51 * s), round(93 + 51 * s)) == 1:
                        this._GenINFO[155] -= 1
                    if this._DN1 >= this._DN2
                        and this._GenINFO[155] < 0
                        and save.Grimoire[round(s + this._GenINFO[150])] < CustomLists.GrimoireUpg[round(s + this._GenINFO[150])][4]:
                        save.OptionsListAccount[floor(330
                          + GrimoireUpg_entry)] = save.OptionsListAccount[round(330
                          + GrimoireUpg_entry)] - Summoning("GrimoireUpgCost", round(s
                          + this._GenINFO[150]), 0)
                        save.Grimoire[round(s + this._GenINFO[150])] = round(save.Grimoire[round(s
                          + this._GenINFO[150])]
                          + 1)
                        save.OptionsListAccount[480] += 1
                        if save.OptionsListAccount[floor(330 + GrimoireUpg_entry)] < 0.1:
                            save.OptionsListAccount[floor(330
                              + GrimoireUpg_entry)] = 0.1
                        temp = cache.DNSM
                        if cache.DNSM.GrimoireTotLV is set:
                            temp = cache.DNSM
                            if cache.DNSM.GrimoireTotLV is set:
                                delete_.GrimoireTotLV
                        this._GenINFO[154] = round(max(3, this._GenINFO[154] / 1.4))
                        this._GenINFO[155] = this._GenINFO[154]
                else:
                    this._DT1 = "艘"
                if save.Grimoire[round(s + this._GenINFO[150])] >= CustomLists.GrimoireUpg[round(s + this._GenINFO[150])][4]:
                    this._DT1 = "艇"
                graphics.drawString(this._DT1, 696, round(56 + 51 * s))
            else:
                graphics.setFont(getFont(472))
                this._DN1 = CustomLists.GrimoireUpg[round(s + this._GenINFO[150])][6]
                  - Summoning("GrimoireUpgTotal", 0, 0)
                this._DT1 = if this._DN1 == 1 then "Just_"
                  + this._DN1 + "_more_upgrade_needed..." else if this._DN1 < 10 then "The_Grimoire_needs_"
                  + this._DN1 + "_more_upgrades..." else if this._DN1 < 50 then "The_Grimoire_requires_"
                  + this._DN1 + "_more_upgrades..." else if this._DN1 < 200 then "The_Grimoire_is_awaiting_"
                  + this._DN1 + "_more_upgrades..." else if this._DN1 < 500 then "The_Grimoire_feels_underleveled_by_"
                  + this._DN1 + "_upgrades..." else "The_Grimoire_lies_dormant,_waiting_for_"
                  + this._DN1 + "_more_upgrades..."
                graphics.drawString(
                    this._DT1,
                    round(506 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(69
                      + 51 * s)
                )
        graphics.setFont(getFont(33))
        this._DL2 = "73 72 99 101 84 76 102".split(" ")
        i = 0
        while i < 7:
            s = i
            i += 1
            if s == 0:
                this._DT1 = str(NotateNumber(Summoning("Grimoire_HP", 0, 0), "Big"))
            elif s == 1:
                this._DT1 = str(NotateNumber(Summoning("Grimoire_DMG", 0, 0), "Big"))
                if Summoning("Grimoire_DMG", 0, 0) > save.OptionsListAccount[356]:
                    save.OptionsListAccount[356] = Summoning("Grimoire_DMG", 0, 0)
            elif s == 2:
                this._DT1 = floor(10 * Summoning("Grimoire_CRITPCT", 0, 0)) / 10 + "%"
            elif s == 3:
                this._DT1 = str(NotateNumber(Summoning("Grimoire_CRITDMG", 0, 0), "MultiplierInfo"))
            elif s == 4:
                this._DT1 = str(NotateNumber(Summoning("Grimoire_ACC", 0, 0), "Big"))
            elif s == 5:
                this._DT1 = str(NotateNumber(Summoning("Grimoire_DEF", 0, 0), "Big"))
            elif s == 6:
                this._DT1 = str(NotateNumber(Summoning("GrimoireBonesDropDEC", 0, 0), "MultiplierInfo"))
            graphics.drawString(this._DT1, round(this._DL2[s]), round(35 + 17 * s))
        this._DT1 = "none"
        graphics.setFont(getFont(109))
        if this._GenINFO[156] == 0:
            this._DT1 = "Enter_Wraith_Form_using_the_other_Talent._It_lets_you_get_bones_from_killing_monsters!_Exit_Wraith_Form_by_reusing_the_talent."
        if this._GenINFO[156] == 5:
            this._DT1 = "You_only_get_ribbons_on_days_you_play_IdleOn._If_your_Shelf_is_full,_the_new_ribbon_will_try_to_combine_with_another."
        if this._GenINFO[156] == 13:
            this._DT1 = "A_Knockout,_or_KO,_is_when_you_kill_the_target_monster_in_a_single_hit_using_your_bare_hands,_no_spears_allowed!"
        if this._GenINFO[156] == 21:
            this._DT1 = "An_Elimination_is_when_you_defeat_the_entire_map_of_target_monsters_before_any_of_them_respawn!"
        if this._GenINFO[156] == 31:
            this._DT1 = "An_Annihilation_is_when_you_defeat_200_target_monsters_within_60_seconds_of_entering_their_map!"
        if not (this._GenINFO[156] != 24
            and this._GenINFO[156] != 35
            and this._GenINFO[156] != 39
            and this._GenINFO[156] != 44):
            this._DT1 = "This_bonus_affects_all_your_players,_all_the_time!_It_has_nothing_to_do_with_Wraith_Form_or_your_Death_Bringer."
        if "none" != this._DT1:
            this._DL1 = []
            this._DL1.push(140)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for index3 in range(len(this._DL2)):
                graphics.drawString(str(this._DL2[index3]), 14, round(205
                  + 17 * index3))
```

**Uses:** `ActionBlock`, `AdjustImgInst`, `ArbitraryCode`, `CommaNotation`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `MovementBlocker`, `NotateNumber`, `PlaySound`, `RoyalG`, `Stuff2`, `Summoning`, `Trigg`, `drawString`, `getLOG`, `getTextWidth`, `get_rotation`, `get_y`, `indexOf`, `linesofText`, `organizeCoinTXT`, `push`, `setFont`, `set_letterSpacing`, `set_rotation`, `split`  
**Reads:** `BlockMovement`, `CharacterClass`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyList`, `DummyNumber`, `DummyPixelType`, `Grimoire`, `KillsLeft2Advance`, `MenuType`, `MenuType2`, `Money`, `MonsterDefinitionsGET`, `OptionsListAccount`, `PixelHelperActor`, `QuestComplete`, `QuestStatus`, `RoyalG`, `RoyalMaps`, `TimeAway`, `UpgVault`  

### _event_Hole

**Inputs:** `graphics`, `i`, `n`

**Tables:** `CosmoUpgrades[*][*][2]`, `CosmoUpgrades[*][*][3]`, `GodsInfo[*][0]`, `HolesBuildings[*][0]`, `HolesBuildings[*][2]`, `HolesBuildings[*][5]`, `HolesInfo[*]`, `HolesInfo[*][*]`, `HolesInfo[20][*]`, `HolesInfo[22][*]`, `HolesInfo[24][*]`, `HolesInfo[25][*]`, `HolesInfo[27][*]`, `HolesInfo[29][0]`, `HolesInfo[40][*]`, `HolesInfo[49]`, `HolesInfo[49][*]`, `HolesInfo[50][*]`, `HolesInfo[51][*]`, `HolesInfo[52][*]`, `HolesInfo[53][*]`, `HolesInfo[54][*]`, `HolesInfo[68][*]`, `HolesInfo[69][*]`

```python
MeasurementBonusTOTAL_entry = CustomLists.HolesInfo[52 = MeasurementBonusTOTAL][floor(this._DRI)]
BuildCost_entry = floor(CustomLists.HolesInfo[40 = BuildCost][floor(this._GenINFO[48])])
if this.wrapper.enabled and save.CurrentMap == 216:
    n = save.OtherPlayers
    i = str(save.UserInfo[0])
    if n[i].getY() > 500:
        setDrawingLayerToActorLayer(save.PixelHelperActor[12])
        this._DT1 = "ç^^^^^^"
        for index in range(30):
            if not (index < Holes("CavernsOwned", 0, 0)):
                break
            if index == save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]:
                this._DT1 = if index < 5 then this._DT1
                  + "è" else if index < 10 then this._DT1
                  + "ä" else if index < 15 then this._DT1
                  + "|" else if index < 20 then this._DT1
                  + "œ" else if index < 25 then this._DT1
                  + "ë" else this._DT1 + "Œ"
            else:
                this._DT1 = if index < 5 then this._DT1
                  + "à" else if index < 10 then this._DT1
                  + "È" else if index < 15 then this._DT1
                  + '"' else if index < 20 then this._DT1
                  + "Ù" else if index < 25 then this._DT1
                  + "Ä" else this._DT1 + "ù"
        this._DT1 += "À"
        graphics.setFont(getFont(650))
        graphics.drawString(this._DT1, 9, 453)
        graphics.drawString("ç^", 0, 453)
        this._DT1 = "ö"
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 0:
            this._DT1 = "Ö"
        graphics.drawString(this._DT1, 97, 457)
        this._DT1 = "Ü"
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] >= Holes("CavernsOwned", 0, 0) - 1:
            this._DT1 = "æ"
        graphics.drawString(this._DT1, 119, 457)
        graphics.drawString("Æ", 814, 453)
        graphics.setFont(getFont(652))
        this._DT1 = Holes("OpalsOwnedToInvest", 0, 0) + "本"
        graphics.drawString(
            this._DT1,
            round(845 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 456
        )
        graphics.setFont(getFont(322))
        this._DT1 = "CAVERN_" + round(
            save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] + 1
        )
        graphics.drawString(
            this._DT1,
            round(55 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 460
        )
        if this._GenINFO[55] != 0
            and save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 2:
            if this._GenINFO[60] != this._GenINFO[61]:
                this._GenINFO[61] = this._GenINFO[60]
                temp = this.attributeTweens._Score
                if null == temp:
                    (temp = new TweenFloat()).doOnUpdate():
                        this._Score = temp.value
                    this.attributeTweens._Score = temp
                temp.tween(this._Score, this._GenINFO[61], Easing.quadOut, 300)
            graphics.setFont(getFont(223))
            graphics.alpha = 100 * this._UIinventory15[46][0].get_alpha() / 100
            this._DT1 = "~" + CommaNotation(this._Score)
            graphics.drawString(
                this._DT1,
                round(486 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 197
            )
            graphics.setFont(getFont(475))
            graphics.alpha = 50 * this._UIinventory15[46][0].get_alpha() / 100
            this._DT1 = "掘" + CommaNotation(Holes("HoundNextOpalScoreReq", 0, 0))
            graphics.drawString(
                this._DT1,
                round(486 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 170
            )
            graphics.alpha = 1
            AdjustImgInst(
                "width", this._UIinventory15[46][1], 100
                * round(
                    -266
                    * max(
                        0,
                        (Holes("FearMAX", 0, 0) - this._GenINFO[59])
                        / Holes("FearMAX", 0, 0)
                    )
                )
            )
        graphics.translateToScreen()
        setDrawingLayerToSceneLayer()
    elif save.Holes[11][18] < 99:
        i = 0
        n = getActorsOfType(getActorType(672))
        while i < len(n):
            o = n[i]
            i += 1
            if null != o
                and not o.dead
                and not o.recycled
                and "tribesman" == str(o.getAnimation())
                and o.getCurrentFrame() >= 60
                and o.getCurrentFrame() < 80:
                this._DN1 = o.getXCenter()
                this._DN2 = o.getY()
        this._DT1 = ""
        if save.Holes[11][18] == 1.6:
            this._DT1 = "..._..._..._..._ow..._..._..."
        elif save.Holes[11][18] == 1.65:
            this._DT1 = "..._..._what_just..._what_happened...?"
        elif save.Holes[11][18] == 1.7:
            this._DT1 = "Where_is_everyone?_They..._they_fell_into_the_hole...?"
        elif save.Holes[11][18] == 2:
            this._DT1 = "Quickly,_click_the_campfire._We_will_talk_there..."
        elif save.Holes[11][18] == 2.05:
            this._DT1 = "I_only_ever_explored_one_cavern..._I_think_it_was_some_sort_of_Well?"
        elif save.Holes[11][18] == 2.1:
            this._DT1 = "Click_the_hole,_go_see_it_for_yourself!"
        elif save.Holes[11][18] == 2.2:
            this._DT1 = "Did_you_get_any_opals?_Gimme_some_using_the_'Invest'_button_at_the_Campfire!"
        elif save.Holes[11][18] == 2.3:
            this._DT1 = "More_opals_means_I_level_up_faster_and_can_discover_more_caverns!"
        elif save.Holes[11][18] == 2.4:
            this._DT1 = "We_must_continue_our_efforts!!_We_must_rescue_the_others!!!"
        if this._GenINFO[95] != this._DT1:
            this._GenINFO[94] = ""
            this._GenINFO[95] = this._DT1
            if save.Holes[11][18] == 1.6:
                runLater(4000, this.actor):
                    save.Holes[11][18] = 1.65
            elif save.Holes[11][18] == 1.65:
                runLater(4500, this.actor):
                    save.Holes[11][18] = 1.7
            elif save.Holes[11][18] == 1.7:
                runLater(6000, this.actor):
                    save.Holes[11][18] = 2
            elif save.Holes[11][18] == 2.05:
                runLater(8000, this.actor):
                    save.Holes[11][18] = 2.1
            elif save.Holes[11][18] == 2.3:
                runLater(7000, this.actor):
                    save.Holes[11][18] = 2.4
            elif save.Holes[11][18] == 2.4:
                runLater(8000, this.actor):
                    save.Holes[11][18] = 1000
        if "" != this._GenINFO[95]:
            setDrawingLayerToActorLayer(save.PixelHelperActor[12])
            if len(str(this._GenINFO[94])) < len(str(this._GenINFO[95])):
                this._GenINFO[96] -= 1
                if this._GenINFO[96] <= 0:
                    this._GenINFO[94] = str(this._GenINFO[94])
                      + str(this._GenINFO[95]).charAt(len(str(this._GenINFO[94])))
                    this._GenINFO[96] = 4
            graphics.setFont(getFont(628))
            this._DT1 = "Q"
            while getFont(628).getTextWidth(this._DT1) / Engine.SCALE < getFont(109).getTextWidth(str(this._GenINFO[95])) / Engine.SCALE + 3:
                this._DT1 += "R"
            graphics.drawString(
                (this._DT1 += "S"),
                round(min(960 - getFont(628).getTextWidth(this._DT1)
                  / Engine.SCALE, this._DN1
                  - getFont(628).getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), round(this._DN2
                  - 35)
            )
            graphics.setFont(getFont(109))
            graphics.drawString(
                str(this._GenINFO[94]),
                round(min(966 - getFont(628).getTextWidth(this._DT1)
                  / Engine.SCALE, this._DN1
                  + 6 - getFont(628).getTextWidth(this._DT1)
                  / Engine.SCALE / 2)), round(this._DN2
                  - 28)
            )
            graphics.translateToScreen()
            setDrawingLayerToSceneLayer()
    if this._UIinventory15On[31] == 1:
        graphics.setFont(getFont(650))
        graphics.drawString("ê", 81, round(72 + 46 * this._GenINFO[42]))
        graphics.drawString("Û", 250, 95)
        graphics.setFont(getFont(336))
        this._DT1 = "Æ" + Holes("VillagerLV", this._GenINFO[42], 0)
        graphics.drawString(
            this._DT1,
            round(283 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 104
        )
        graphics.setFont(getFont(109))
        this._DN1 = save.Holes[2][floor(this._GenINFO[42])]
        this._DN2 = Holes("VillagerExpREQ", this._GenINFO[42], 0)
        this._DT1 = if this._DN1 < 1000000
            then str(CommaNotation(this._DN1))
            else str(NotateNumber(this._DN1, "Big"))
        this._DT2 = if this._DN2 < 1000000
            then str(CommaNotation(this._DN2))
            else str(NotateNumber(this._DN2, "Big"))
        graphics.drawString(
            (this._DT1 += "@/@" + this._DT2 + "_xp"),
            round(443 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 116
        )
        graphics.setFont(getFont(652))
        this._DT1 = CommaNotation(save.Holes[3][floor(this._GenINFO[42])]) + "本"
        graphics.drawString(
            this._DT1,
            round(741 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE / 2), 116
        )
        if this._GenINFO[44] >= 0.6
            or save.OptionsListAccount[312] == this._GenINFO[42]
            and Trigg("sin", 0, 3) < 0:
            graphics.drawString("术", 797, 119)
        if (save.OptionsListAccount[313] == 0 or save.Holes[3][floor(this._GenINFO[42])] == 0)
            and this._GenINFO[69] > 0
            and Trigg("sin", 0, 4) < 0:
            graphics.setFont(getFont(675))
            graphics.drawString("U", 567, 46)
        if this._GenINFO[70] != 0:
            graphics.setFont(getFont(652))
            this._DT1 = str(Holes("OpalsOwnedToInvest", 0, 0))
            if this._UIinventory15[48][1].get_y() / Engine.SCALE < 4:
                graphics.drawString(
                    this._DT1,
                    round(267 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2),
                    round(23 + this._UIinventory15[48][1].get_y() / Engine.SCALE)
                )
        if this._GenINFO[44] == 1:
            graphics.setFont(getFont(109))
            this._DT1 = str(CustomLists.HolesInfo[20][floor(this._GenINFO[42])])
            if this._GenINFO[42] == 2:
                this._DT1 += "temp@___@___@_Pts_Left:"
                  + round(Holes("CosmoPtsLeft", 0, 0))
                  + "temp@temp"
            if Holes("VillagerExpPerHour", this._GenINFO[42], 0) < 100000000:
                this._DT1 += "temp@___@_Xp_per_Hr|temp@temp"
                  + CommaNotation(Holes("VillagerExpPerHour", this._GenINFO[42], 0))
            else:
                this._DT1 += "temp@___@_Xp_per_Hr|temp@temp" + NotateNumber(
                    Holes("VillagerExpPerHour", this._GenINFO[42], 0), "Big"
                )
            this._DL1 = []
            this._DL1.push(88)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for index2 in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[index2]),
                    round(907 - graphics.font.getTextWidth(str(this._DL2[index2]))
                      / Engine.SCALE / 2), round(89
                      + 17 * index2)
                )
        if this._GenINFO[42] == 1:
            graphics.setFont(getFont(650))
            graphics.drawString("本", 814, round(165 + this._GenINFO[45]))
            graphics.setFont(getFont(472))
            if this._GenINFO[48] == -1:
                this._DT2 = "No_Schematic_Selected"
                this._DT1 = "Use_materials_found_from_inside_the_hole_to_create_upgrades!_All_created_upgrades_are_permanent."
            else:
                this._DT2 = str(CustomLists.HolesBuildings[BuildCost_entry][0])
                this._DT1 = str(CustomLists.HolesBuildings[BuildCost_entry][5])
                this._DN4 = CustomLists.HolesInfo[40 = BuildCost][floor(this._GenINFO[48])]
                if this._DN4 == 14:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Big"))
                    )
                if this._DN4 == 15:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(pow(1.1, save.Holes[11][1]), "Small"))
                    )
                if this._DN4 == 38:
                    this._DT1 = StringTools.replace(StringTools.replace(this._DT1, "$", str(this._GenINFO[129])), "#", str(round(30
                      * this._GenINFO[129])))
                if this._DN4 == 41:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(pow(1.1, save.Holes[11][3]), "Small"))
                    )
                if this._DN4 == 45:
                    if Holes("B_UPG", this._DN4, 0) < 1000:
                        this._DT1 = StringTools.replace(
                            this._DT1, "}",
                            str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Small"))
                        )
                    else:
                        this._DT1 = StringTools.replace(
                            this._DT1, "}",
                            str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Big"))
                        )
                if not (this._DN4 != 46 and this._DN4 != 47 and this._DN4 != 48):
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Big"))
                    )
                if this._DN4 == 52:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Big"))
                    )
                if this._DN4 == 53:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(1 + Holes("B_UPG", this._DN4, 0)
                          / 100, "Small"))
                    )
                if this._DN4 == 54:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Small"))
                    )
                if this._DN4 == 55:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Big"))
                    )
                if this._DN4 == 56:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Small"))
                    )
                if this._DN4 == 57:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Big"))
                    )
                if this._DN4 == 58:
                    this._DT1 = StringTools.replace(
                        StringTools.replace(
                            this._DT1, "{",
                            str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Big"))
                        ), "#",
                        str(NotateNumber(save.Holes[11][32], "Big"))
                    )
                if this._DN4 == 59:
                    this._DT1 = StringTools.replace(
                        StringTools.replace(
                            StringTools.replace(
                                StringTools.replace(
                                    StringTools.replace(
                                        this._DT1, "{",
                                        str(NotateNumber(Holes("B_UPG", this._DN4, 0), "Big"))
                                    ), "!",
                                    str(CommaNotation(save.Holes[11][33]))
                                ), "#",
                                str(CommaNotation(save.Holes[11][34]))
                            ), "$",
                            str(CommaNotation(save.Holes[11][35]))
                        ), "%",
                        str(CommaNotation(save.Holes[11][36]))
                    )
                if this._DN4 == 72:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(10 * getLOG(save.Holes[11][38]), "Small"))
                    )
                if this._DN4 == 73:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(pow(1.1, getLOG(save.Holes[11][39])), "Small"))
                    )
                if this._DN4 == 76:
                    cache.DNSM.HoleozDN3 = 0
                    for index3 in range(10):
                        if Holes("B_UPG", 76, 1) == 1:
                            n = cache.DNSM
                            n.HoleozDN3 = cache.DNSM.HoleozDN3
                              + ceil(getLOG(save.Holes[9][round(20 + index3)]))
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(pow(1.02, cache.DNSM.HoleozDN3), "Small"))
                    )
                if this._DN4 == 80:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(pow(1.1, save.Holes[11][5]), "Small"))
                    )
                if this._DN4 == 82:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Holes("B_UPG", 82, 20), "Small"))
                    )
                if this._DN4 == 83:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Holes("B_UPG", 83, 40), "Small"))
                    )
                if this._DN4 == 84:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(Holes("B_UPG", 84, 100), "Small"))
                    )
                if this._DN4 == 94:
                    this._DT1 = StringTools.replace(
                        this._DT1, "{",
                        str(NotateNumber(pow(1.1, save.Holes[11][7]), "Small"))
                    )
            graphics.drawString(
                this._DT2,
                round(437 - graphics.font.getTextWidth(this._DT2)
                  / Engine.SCALE / 2), 363
            )
            graphics.setFont(getFont(109))
            this._DL1 = []
            this._DL1.push(420)
            this._DL1.push(0)
            this._DL1.push("")
            this._Fonto = getFont(109)
            this._DL1.push(this._Fonto)
            this._DL2 = linesofText(this._DT1, this._DL1)
            for r in range(len(this._DL2)):
                graphics.drawString(
                    str(this._DL2[r]),
                    round(437 - graphics.font.getTextWidth(str(this._DL2[r]))
                      / Engine.SCALE / 2), round(-9
                      * (len(this._DL2) - 1) + 18
                      * r + 401)
                )
            graphics.setFont(getFont(675))
            this._DT1 = "B"
            if Holes("CanWeAffordCreate", this._GenINFO[48], 0) == 0
                or isMouseDown()
                and IsXYmouseWithinBounds(682, 820, 359, 410) == 1:
                this._DT1 = "C"
            if this._GenINFO[48] != -1 and save.Holes[13][BuildCost_entry] != 1:
                graphics.drawString(this._DT1, 691, 365)
            for r in range(len(this._UIinventory15[37])):
                this._DN1 = round(6 * floor(this._GenINFO[46]) + r)
                if this._DN1 < Holes("SchematicsAvailable", 0, 0):
                    if save.Holes[13][floor(CustomLists.HolesInfo[40 = BuildCost][floor(this._DN1)])] == 1:
                        graphics.setFont(getFont(137))
                        this._DT1 = "Created@\\"
                        graphics.drawString(
                            this._DT1,
                            round(262 - graphics.font.getTextWidth(this._DT1)
                              / Engine.SCALE / 2 + 99
                              * (r - 6 * floor(r / 6))), round(231
                              + 95 * floor(r / 6))
                        )
                    else:
                        this._Fonto = getFont(492)
                        if Holes("CanWeAffordCreate", this._DN1, 0) == 0:
                            this._Fonto = getFont(315)
                        graphics.setFont(this._Fonto)
                        this._DT1 = str(NotateNumber(Holes("BuildCost", this._DN1, 0), "TinyE"))
                        graphics.drawString(
                            this._DT1,
                            round(264 - (this._Fonto.getTextWidth(this._DT1)
                              / Engine.SCALE + 26) / 2
                              + 99 * (r - 6 * floor(r / 6))), round(231
                              + 95 * floor(r / 6))
                        )
                        graphics.setFont(getFont(675))
                        graphics.drawString(
                            str(CustomLists.HolesInfo[29][0]).charAt(floor(CustomLists.HolesBuildings[floor(CustomLists.HolesInfo[40 = BuildCost][floor(this._DN1)])][2])),
                            round(266 - (this._Fonto.getTextWidth(this._DT1)
                              / Engine.SCALE * -1 + 26)
                              / 2 + 99 * (r - 6 * floor(r / 6))), round(219
                              + 95 * floor(r / 6))
                        )
            if this._GenINFO[48] != -1 and save.Holes[13][BuildCost_entry] == 0:
                graphics.setFont(getFont(109))
                if Holes("CanWeAffordCreate", this._GenINFO[48], 0) == 0:
                    graphics.setFont(getFont(315))
                this._DT1 = NotateNumber(max(0, save.Holes[9][floor(CustomLists.HolesBuildings[BuildCost_entry][2])]), "Big")
                  + ("/" + NotateNumber(Holes("BuildCost", this._GenINFO[48], 0), "Big"))
                graphics.drawString(
                    this._DT1,
                    round(
                        750
                        - (
                            getFont(109).getTextWidth(this._DT1) / Engine.SCALE + 26
                        ) / 2
                    ), 415
                )
                graphics.setFont(getFont(675))
                graphics.drawString(
                    str(CustomLists.HolesInfo[29][0]).charAt(floor(CustomLists.HolesBuildings[BuildCost_entry][2])),
                    round(
                        752
                        - (
                            getFont(109).getTextWidth(this._DT1)
                              / Engine.SCALE * -1 + 26
                        ) / 2
                    ), 404
                )
        if this._GenINFO[42] == 2:
            _UIinventory15_value = this._UIinventory15[36][1].get_x() / Engine.SCALE
            _UIinventory15_value2 = this._UIinventory15[36][1].get_y() / Engine.SCALE
            if Holes("CanWeEnhanceCosmo", 0, 0) == 1:
                graphics.setFont(getFont(650))
                this._DT2 = "Ÿ,Â,â,Ê,Ç,ÿ"
                for index4 in range(3):
                    this._DN1 = index4
                    for index5 in range(len(CustomLists.HolesInfo[round(2 + this._DN1)])):
                        this._DN2 = index5
                        if save.Holes[round(4 + this._DN1)][floor(this._DN2)] > 0:
                            for index6 in range(floor(Holes("EnhanceMaxLV", this._DN1, this._DN2))):
                                if round(save.Holes[round(4 + this._DN1)][floor(this._DN2)] - 1) > index6:
                                    this._DT1 = str(this._DT2.split(",")[floor(1
                                      + 2 * this._DN1)])
                                else:
                                    this._DT1 = str(this._DT2.split(",")[floor(2
                                      * this._DN1)])
                                this._DN3 = round(
                                    CustomLists.HolesInfo[round(2
                                      + this._DN1)][round(2
                                      * this._DN2)]
                                    + CustomLists.HolesInfo[round(7
                                      + Holes("EnhanceMaxLV", this._DN1, this._DN2)
                                      + 4 * this._DN1)][round(2
                                      * index6)]
                                )
                                this._DN4 = round(
                                    CustomLists.HolesInfo[round(2
                                      + this._DN1)][round(1
                                      + 2 * this._DN2)]
                                    + CustomLists.HolesInfo[round(7
                                      + Holes("EnhanceMaxLV", this._DN1, this._DN2)
                                      + 4 * this._DN1)][round(1
                                      + 2 * index6)]
                                )
                                if not ("-1,-1" != this._GenINFO[43]
                                    and this._DN3 + 11 > _UIinventory15_value
                                    and this._DN3 + 18 < _UIinventory15_value + 314
                                    and this._DN4 + 11 > _UIinventory15_value2
                                    and this._DN4 + 18 < _UIinventory15_value2 + 165):
                                    graphics.drawString(this._DT1, this._DN3, this._DN4)
            if "-1,-1" != this._GenINFO[43]:
                this._DL1 = []
                this._DL1.push(_UIinventory15_value)
                this._DL1.push(_UIinventory15_value2)
                graphics.setFont(getFont(95))
                graphics.drawString("\\", round(this._DL1[0]
                  + 1), round(this._DL1[1] + 1))
                this._DN4 = 0
                if isMouseDown()
                    and IsXYmouseWithinBounds(this._DL1[0] + 104, this._DL1[0] + 104 + 90, this._DL1[1] + 98, this._DL1[1] + 98 + 42) == 1:
                    this._DN4 = 1
                if Holes("CosmoPtsLeft", 0, 0) <= 0:
                    this._DN4 = 1
                if str(this._GenINFO[43]).split(",")[0] == 0:
                    this._DT1 = if this._DN4 == 0 then "ü" else "Ô"
                if str(this._GenINFO[43]).split(",")[0] == 1:
                    this._DT1 = if this._DN4 == 0 then "ß" else "Î"
                if str(this._GenINFO[43]).split(",")[0] == 2:
                    this._DT1 = if this._DN4 == 0 then "ô" else "î"
                if save.Holes[round(4 + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])] < 1
                    or save.Holes[round(4 + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])] < Holes("EnhanceMaxLV", str(this._GenINFO[43]).split(",")[0], str(this._GenINFO[43]).split(",")[1]) + 1
                    and Holes("CanWeEnhanceCosmo", 0, 0) == 1:
                    graphics.setFont(getFont(650))
                    graphics.drawString(this._DT1, round(this._DL1[0]
                      + 106), round(this._DL1[1]
                      + 101))
                    this._DN1 = 0
                    this._DT1 = "Ë"
                    if this._DN4 == 1:
                        this._DN1 = 2
                    if save.Holes[round(4 + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])] > 0
                        and Holes("CanWeEnhanceCosmo", 0, 0) == 1:
                        this._DT1 = "û"
                    graphics.drawString(this._DT1, round(this._DL1[0]
                      + 106), round(this._DL1[1]
                      + (102 + this._DN1)))
                if str(this._GenINFO[43]).split(",")[0] == 0:
                    graphics.setFont(getFont(74))
                    this._DT2 = "#"
                elif str(this._GenINFO[43]).split(",")[0] == 1:
                    graphics.setFont(getFont(108))
                    this._DT2 = "É"
                else:
                    graphics.setFont(getFont(151))
                    this._DT2 = "ï"
                this._DT1 = str(CustomLists.CosmoUpgrades[floor(str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])][2]).toUpperCase()
                graphics.drawString(
                    this._DT1,
                    round(this._DL1[0] + (150
                      - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2)), round(this._DL1[1]
                      + 10)
                )
                graphics.setFont(getFont(650))
                graphics.drawString(this._DT2, round(this._DL1[0]
                  + 21), round(this._DL1[1]
                  + 27))
                graphics.setFont(getFont(319))
                graphics.drawString(
                    str(round(Holes("CosmoPtsLeft", 0, 0))), round(this._DL1[0]
                      + 62), round(this._DL1[1]
                      + 132)
                )
                if Holes("CanWeEnhanceCosmo", 0, 0) == 1
                    and save.Holes[round(4 + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])] > 0:
                    graphics.setFont(getFont(319))
                    this._DT1 = "&@" + round(save.Holes[round(4
                      + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])]
                      - 1) + "]" + Holes("EnhanceMaxLV", str(this._GenINFO[43]).split(",")[0], str(this._GenINFO[43]).split(",")[1])
                    graphics.drawString(
                        this._DT1,
                        round(this._DL1[0] + (249
                          - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2)), round(this._DL1[1]
                          + 132)
                    )
                else:
                    graphics.setFont(getFont(650))
                    graphics.drawString("Ï", round(this._DL1[0]
                      + 190), round(this._DL1[1]
                      + 114))
                if "-1,-1" != this._GenINFO[43]:
                    graphics.setFont(getFont(650))
                    if str(this._GenINFO[43]).split(",")[0] == 0:
                        this._DT1 = "/"
                        this._DN1 = -7
                        this._DN2 = -6
                    elif str(this._GenINFO[43]).split(",")[0] == 1:
                        this._DT1 = "="
                        this._DN2 = -7
                        this._DN1 = -7
                    else:
                        this._DT1 = "é"
                        this._DN2 = -6
                        this._DN1 = -6
                    graphics.drawString(
                        this._DT1,
                        round(CustomLists.HolesInfo[round(2
                          + str(this._GenINFO[43]).split(",")[0])][round(2
                          * round(str(this._GenINFO[43]).split(",")[1]))]
                          + this._DN1),
                        round(CustomLists.HolesInfo[round(2
                          + str(this._GenINFO[43]).split(",")[0])][round(1
                          + 2 * str(this._GenINFO[43]).split(",")[1])]
                          + this._DN2)
                    )
                if str(this._GenINFO[43]).split(",")[0] == 0:
                    graphics.setFont(getFont(315))
                elif str(this._GenINFO[43]).split(",")[0] == 1:
                    graphics.setFont(getFont(475))
                else:
                    graphics.setFont(getFont(137))
                this._DT1 = str(CustomLists.CosmoUpgrades[floor(str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])][3])
                this._DN4 = Holes("CosmoBonusQTY", str(this._GenINFO[43]).split(",")[0], str(this._GenINFO[43]).split(",")[1])
                this._DT1 = StringTools.replace(this._DT1, "{", str(this._DN4))
                this._DT1 = StringTools.replace(this._DT1, "}", str(round(100
                  * (1 + this._DN4 / 100)) / 100))
                this._DT1 = StringTools.replace(this._DT1, "+", "{")
                this._DT1 = StringTools.replace(this._DT1, "|", str(round(this._DN4
                  * Holes("CosSchBlt", 0, 0))))
                this._DT1 = StringTools.replace(this._DT1, "$", str(round(this._DN4
                  * floor(Holes("LeastOpalsInVillager", 0, 0) / 5))))
                if str(this._GenINFO[43]).split(",")[0] == 2
                    and str(this._GenINFO[43]).split(",")[1] == 0:
                    if Companions(0 = King Doot) == 1:
                        this._DT1 = StringTools.replace("The_Divine_feel_their_obsolescence,_and_grant_+{%_ALL_STAT_for_all_your_characters..._may_your_stats_loom_large!", "{", str(15
                          * this._DN4))
                        this._DT1 = StringTools.replace(this._DT1, "+", "{")
                    else:
                        this._DT1 = StringTools.replace(
                            this._DT1, "Y", "`__"
                            + CustomLists.GodsInfo[floor(save.Holes[11][29])][0] + "__洒"
                        )
                        this._DT1 = if this._DN4 > 1
                            then StringTools.replace(StringTools.replace(this._DT1, "Z", "`__"
                              + CustomLists.GodsInfo[floor(save.Holes[11][30])][0]
                              + "__洒"), "this_god", "these_gods") else StringTools.replace(this._DT1, "Z", "")
                this._DL1 = []
                this._DL1.push(260)
                this._DL1.push(0)
                this._DL1.push("")
                this._Fonto = getFont(109)
                this._DL1.push(this._Fonto)
                this._DL2 = linesofText(this._DT1, this._DL1)
                for index7 in range(len(this._DL2)):
                    graphics.drawString(
                        str(this._DL2[index7]),
                        round(_UIinventory15_value
                          + 153 - graphics.font.getTextWidth(str(this._DL2[index7]))
                          / Engine.SCALE / 2), round(_UIinventory15_value2
                          + 64 + (-8 * (len(this._DL2) - 1) + 18 * index7))
                    )
        if this._GenINFO[42] == 3:
            graphics.setFont(getFont(675))
            graphics.drawString("灾", 814, round(164 + this._GenINFO[119]))
            for index8 in range(5):
                this._DRI = round(index8 + floor(this._GenINFO[120]))
                if this._DRI < Holes("MeasurementsOwned", 0, 0):
                    graphics.setFont(getFont(324))
                    graphics.drawString(
                        str(CustomLists.HolesInfo[49][floor(min(this._DRI, len(CustomLists.HolesInfo[49])
                          - 1))]), 220, round(165
                          + 55 * index8)
                    )
                    graphics.setFont(getFont(95))
                    graphics.drawString("誠", 237, round(174 + 55 * index8))
                    this._DT1 = str(save.Holes[22][floor(this._DRI)])
                    graphics.drawString(
                        this._DT1,
                        round(243 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(190
                          + 55 * index8)
                    )
                    graphics.setFont(getFont(675))
                    if isMouseDown()
                        and IsXYmouseWithinBounds(266, 365, 155 + 55 * index8, 201 + 55 * index8) == 1
                        or Holes("CanWeAffordMeasurement", this._DRI, 0) == 0:
                        this._DT1 = "涛"
                    else:
                        this._DT1 = "液"
                    graphics.drawString(this._DT1, 280, round(166 + 55 * index8))
                    graphics.setFont(getFont(109))
                    if Holes("CanWeAffordMeasurement", this._DRI, 0) == 0:
                        graphics.setFont(getFont(315))
                    this._DT1 = NotateNumber(max(0, save.Holes[9][floor(CustomLists.HolesInfo[50 = CanWeAffordMeasurement][floor(this._DRI)])]), "Big")
                      + ("/" + NotateNumber(Holes("MeasurementCost", this._DRI, 0), "Big"))
                    graphics.drawString(
                        this._DT1,
                        round(317 - (getFont(109).getTextWidth(this._DT1)
                          / Engine.SCALE + 26) / 2), round(200
                          + 55 * index8)
                    )
                    graphics.setFont(getFont(675))
                    graphics.drawString(
                        str(CustomLists.HolesInfo[29][0]).charAt(floor(CustomLists.HolesInfo[50 = CanWeAffordMeasurement][floor(this._DRI)])),
                        round(320 - (getFont(109).getTextWidth(this._DT1)
                          / Engine.SCALE * -1 + 26)
                          / 2), round(189 + 55 * index8)
                    )
                    graphics.setFont(getFont(324))
                    graphics.drawString(
                        str(CustomLists.HolesInfo[51][floor(this._DRI)]), 369, round(164
                          + 55 * index8)
                    )
                    graphics.setFont(getFont(319))
                    this._DN3 = floor(10 * Holes("MeasurementBaseBonus", this._DRI, 0))
                      / 10
                    this._DT2 = StringTools.replace(str(CustomLists.HolesInfo[54][floor(this._DRI)]), "{", str(this._DN3))
                    graphics.drawString(StringTools.replace(this._DT2, "|", "temp"), 411, round(173
                      + 55 * index8))
                    if MeasurementBonusTOTAL_entry == 2:
                        graphics.setFont(getFont(555))
                    elif MeasurementBonusTOTAL_entry == 3:
                        graphics.setFont(getFont(244))
                    elif MeasurementBonusTOTAL_entry == 1:
                        graphics.setFont(getFont(151))
                    elif MeasurementBonusTOTAL_entry == 4:
                        graphics.setFont(getFont(108))
                    elif MeasurementBonusTOTAL_entry == 7:
                        graphics.setFont(getFont(322))
                    elif MeasurementBonusTOTAL_entry == 0:
                        graphics.setFont(getFont(74))
                    elif MeasurementBonusTOTAL_entry == 6:
                        graphics.setFont(getFont(107))
                    elif MeasurementBonusTOTAL_entry == 8:
                        graphics.setFont(getFont(323))
                    elif MeasurementBonusTOTAL_entry == 9:
                        graphics.setFont(getFont(244))
                    elif MeasurementBonusTOTAL_entry == 10:
                        graphics.setFont(getFont(360))
                    graphics.drawString("小", 394, round(186 + 55 * index8))
                    this._DN1 = Holes("MeasurementMulti", MeasurementBonusTOTAL_entry, 0)
                    this._DN2 = Holes("MeasurementQTYfound", MeasurementBonusTOTAL_entry, 0)
                    this._DT1 = if this._DN2 < 1000000
                        then str(CommaNotation(this._DN2))
                        else str(NotateNumber(this._DN2, "Big"))
                    if MeasurementBonusTOTAL_entry == 10:
                        graphics.drawString("千"
                          + StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "")
                          + "__[" + this._DT1 + "temp"
                          + CustomLists.HolesInfo[53][floor(MeasurementBonusTOTAL_entry)]
                          + "\\", 424, round(193 + 55 * index8))
                    else:
                        graphics.drawString(
                            "千"
                            + StringTools.replace(str(NotateNumber(this._DN1, "MultiplierInfo")), "#", "")
                            + "__(" + this._DT1 + "temp"
                            + CustomLists.HolesInfo[53][floor(MeasurementBonusTOTAL_entry)]
                              + ")", 424, round(193
                              + 55 * index8)
                        )
                    graphics.setFont(getFont(324))
                    graphics.drawString("泳", 675, round(166 + 55 * index8))
                    this._DT1 = StringTools.replace(
                        str(CustomLists.HolesInfo[54][floor(this._DRI)]), "{",
                        str(NotateNumber(Holes("MeasurementBonusTOTAL", this._DRI, 0), "Big"))
                    )
                    graphics.drawString(
                        str(this._DT1.split("|")[0]),
                        round(733 - graphics.font.getTextWidth(str(this._DT1.split("|")[0]))
                          / Engine.SCALE / 2), round(180
                          + 55 * index8)
                    )
                    graphics.drawString(
                        str(this._DT1.split("|")[1]),
                        round(733 - graphics.font.getTextWidth(str(this._DT1.split("|")[1]))
                          / Engine.SCALE / 2), round(196
                          + 55 * index8)
                    )
        if this._GenINFO[42] == 4:
            graphics.setFont(getFont(707))
            graphics.drawString("L", 208, 413)
            graphics.drawString(str(round(this._GenINFO[183])), 257, 415)
            graphics.setFont(getFont(352))
            this._DT1 = "Study_Rate:" + CommaNotation(Holes("BolaiaStudyRate", 0, 0))
              + "/hr"
            graphics.drawString(
                this._DT1,
                round(807 - graphics.font.getTextWidth(this._DT1) / Engine.SCALE), 422
            )
            graphics.setFont(getFont(109))
            this._DT1 = str(CustomLists.HolesInfo[68][floor(save.Holes[11][61])])
            graphics.drawString(
                this._DT1,
                round(584 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 427
            )
            graphics.setFont(getFont(360))
            this._DT1 = "<"
            if this._GenINFO[183] == 0:
                this._DT1 = "{"
            graphics.drawString(this._DT1, 212, 418)
            this._DT1 = ">"
            if this._GenINFO[183] == ceil((Holes("CavernsOwned", 0, 0) - 5) / 5):
                this._DT1 = "}"
            graphics.drawString(this._DT1, 234, 418)
            i = 0
            while i < 5:
                r = i
                i += 1
                if r < len(this._UIinventory15[36]):
                    graphics.alpha = 100 * this._UIinventory15[36][r].get_alpha() / 100
                    this._DN3 = this._UIinventory15[36][r].get_x() / Engine.SCALE
                    this._DN4 = this._UIinventory15[36][r].get_y() / Engine.SCALE
                    graphics.setFont(getFont(707))
                    if save.Holes[11][61] == round(r + 5 * this._GenINFO[183]):
                        this._DT1 = "X"
                    elif save.Holes[11][61] - 1 != round(r + 5 * this._GenINFO[183])
                        and save.Holes[11][61] + 1 != round(r + 5 * this._GenINFO[183])
                        or GamingStatType("SuperBitType", 43, 0) != 1:
                        this._DT1 = "Y"
                    else:
                        this._DT1 = "s"
                    graphics.drawString(this._DT1, round(5
                      + this._DN3), round(211
                      + this._DN4))
                    graphics.setFont(getFont(169))
                    this._DT1 = str(CustomLists.HolesInfo[68][round(r
                      + 5 * this._GenINFO[183])])
                    graphics.drawString(
                        this._DT1,
                        round(49 + this._DN3 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(8
                          + this._DN4)
                    )
                    this._DN1 = 0
                    if save.Holes[26][round(r + 5 * this._GenINFO[183])] == 0:
                        graphics.setFont(getFont(95))
                    elif save.Holes[26][round(r + 5 * this._GenINFO[183])] == 1:
                        graphics.setFont(getFont(650))
                    elif save.Holes[26][round(r + 5 * this._GenINFO[183])] == 2:
                        graphics.setFont(getFont(651))
                    elif save.Holes[26][round(r + 5 * this._GenINFO[183])] == 3:
                        graphics.setFont(getFont(652))
                    else:
                        if save.Holes[26][round(r + 5 * this._GenINFO[183])] == 4:
                            graphics.setFont(getFont(108))
                        elif save.Holes[26][round(r + 5 * this._GenINFO[183])] == 5:
                            graphics.setFont(getFont(244))
                        else:
                            graphics.setFont(getFont(74))
                        this._DN1 = 2
                    this._DT1 = "誠" + round(save.Holes[26][round(r
                      + 5 * this._GenINFO[183])])
                    graphics.drawString(
                        this._DT1,
                        round(115 + this._DN3 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE), round(3
                          + this._DN1 + this._DN4)
                    )
                    graphics.setFont(getFont(80))
                    this._DT1 = NotateNumber(save.Holes[27][round(r + 5 * this._GenINFO[183])], "Big")
                      + ("/" + NotateNumber(Holes("StudyReqForBolaia", round(r + 5 * this._GenINFO[183]), 0), "Big"))
                    graphics.drawString(
                        this._DT1,
                        round(63 + this._DN3 - graphics.font.getTextWidth(this._DT1)
                          / Engine.SCALE / 2), round(25
                          + this._DN4)
                    )
                    graphics.setFont(getFont(169))
                    this._DT1 = str(CustomLists.HolesInfo[69][round(r
                      + 5 * this._GenINFO[183])])
                    this._DT1 = StringTools.replace(this._DT1, "{", str(round(Holes("StudyBolaiaBonuses", round(r + 5 * this._GenINFO[183]), 0))))
                    this._DT1 = StringTools.replace(this._DT1, "}", str(round(100
                      * (1 + Holes("StudyBolaiaBonuses", round(r + 5 * this._GenINFO[183]), 0) / 100))
                      / 100))
                    if save.Holes[26][round(r + 5 * this._GenINFO[183])] < 1:
                        this._DT1 = "???temp??temp????temp@temp(Study_this_cavern_to_find_its_secret_bonus)"
                    this._DL1 = []
                    this._DL1.push(102)
                    this._DL1.push(0)
                    this._DL1.push("")
                    this._Fonto = getFont(109)
                    this._DL1.push(this._Fonto)
                    this._DL2 = linesofText(this._DT1, this._DL1)
                    for index9 in range(len(this._DL2)):
                        graphics.drawString(
                            str(this._DL2[index9]),
                            round(this._DN3 + 68 - graphics.font.getTextWidth(str(this._DL2[index9]))
                              / Engine.SCALE / 2), round(this._DN4
                              + 52 + (-0 * (len(this._DL2) - 1) + 18 * index9))
                        )
                    if this._UIinventory15On[37][r] == 1:
                        this._UIinventory15[37][r].set_alpha(100
                          * this._UIinventory15[36][r].get_alpha()
                          / 100)
                        setXForImage(this._UIinventory15[37][r], round(14 + this._DN3))
                        setYForImage(this._UIinventory15[37][r], round(38 + this._DN4))
                        AdjustImgInst(
                            "width", this._UIinventory15[37][r], 100
                            * floor(
                                101
                                * max(
                                    0,
                                    min(
                                        1,
                                        save.Holes[27][round(r
                                          + 5 * this._GenINFO[183])]
                                        / Holes("StudyReqForBolaia", round(r
                                          + 5 * this._GenINFO[183]), 0)
                                    )
                                )
                            )
                        )
                        if save.Holes[27][round(r + 5 * this._GenINFO[183])] >= Holes("StudyReqForBolaia", round(r + 5 * this._GenINFO[183]), 0):
                            save.Holes[27][round(r
                              + 5 * this._GenINFO[183])] -= Holes("StudyReqForBolaia", round(r
                              + 5 * this._GenINFO[183]), 0)
                            save.Holes[26][round(r
                              + 5 * this._GenINFO[183])] = round(save.Holes[26][round(r
                              + 5 * this._GenINFO[183])]
                              + 1)
            graphics.alpha = 1
    if save.MenuType2 == 69:
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 0:
            if this._GenINFO[53] == -1:
                graphics.setFont(getFont(244))
                this._DT1 = "THE_WELL"
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 172
                )
                graphics.setFont(getFont(652))
                this._DT1 = "言" + save.Holes[7][0] + "本"
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 260
                )
                graphics.setFont(getFont(675))
                graphics.drawString("D", 371, 191)
                this._Fonto = getFont(137)
                if Holes("CanWeAfford_Well", 0, 0) == 0:
                    this._Fonto = getFont(315)
                    graphics.drawString("G", 466, 228)
                graphics.setFont(this._Fonto)
                this._DT1 = str(NotateNumber(Holes("WellOpal_cost", 0, 0), "TinyE"))
                graphics.drawString(
                    this._DT1,
                    round(424 - (this._Fonto.getTextWidth(this._DT1)
                      / Engine.SCALE + 26) / 2), 234
                )
                graphics.setFont(getFont(675))
                graphics.drawString(
                    "`",
                    round(426 - (this._Fonto.getTextWidth(this._DT1)
                      / Engine.SCALE * -1 + 26)
                      / 2), 223
                )
                graphics.drawString("E", 500, 191)
                if Holes("B_UPG", 12, 1) == 0:
                    graphics.drawString("F", 501, 192)
                else:
                    graphics.setFont(getFont(544))
                    this._DT1 = "m"
                    if save.Holes[11][10] == 1:
                        this._DT1 = "n"
                    graphics.drawString(
                        this._DT1,
                        round(518 + 32 * save.Holes[11][10]), 231
                    )
            else:
                graphics.setFont(getFont(650))
                graphics.drawString("欢", 380, 215)
                if save.Holes[9][floor(save.Holes[10][floor(this._GenINFO[53])])] < 0
                    or save.Holes[10][floor(this._GenINFO[53])] == 9:
                    graphics.drawString("次", 557, 223)
                if save.Holes[10][floor(this._GenINFO[53])] == 0:
                    graphics.drawString("欠", 557, 248)
                graphics.setFont(getFont(675))
                if save.Holes[9][floor(save.Holes[10][floor(this._GenINFO[53])])] < 0:
                    this._DT1 = "|"
                else:
                    this._DT1 = str(save.Holes[10][floor(this._GenINFO[53])])
                graphics.drawString(this._DT1, 380, 225)
                graphics.setFont(getFont(472))
                if Holes("BucketFillRate", this._GenINFO[53], 0) < 1000000000:
                    this._DT1 = CommaNotation(Holes("BucketFillRate", this._GenINFO[53], 0))
                      + "/hr"
                else:
                    this._DT1 = NotateNumber(
                        Holes("BucketFillRate", this._GenINFO[53], 0), "Big"
                    ) + "/hr"
                this._DN1 = 480 - (graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE + 90) / 2
                graphics.drawString(this._DT1, round(this._DN1 + 90), 197)
                graphics.setFont(getFont(650))
                graphics.drawString("纤", round(this._DN1), 193)
                graphics.setFont(getFont(360))
                this._DT1 = "<"
                if not (this._GenINFO[53] % 2 != 0
                    or Holes("BucketsOwned", 0, 0) > this._GenINFO[53] + 2):
                    this._DT1 = "{"
                graphics.drawString(this._DT1, 411, 172)
                this._DT1 = ">"
                if this._GenINFO[53] == 0
                    and Holes("BucketsOwned", 0, 0) == 1
                    or this._GenINFO[53] % 2 == 1
                    and not (Holes("BucketsOwned", 0, 0) > this._GenINFO[53] + 2):
                    this._DT1 = "}"
                graphics.drawString(this._DT1, 528, 172)
                graphics.setFont(getFont(109))
                this._DT1 = "Bucket_" + round(this._GenINFO[53] + 1)
                graphics.drawString(
                    this._DT1,
                    round(480 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), 176
                )
            i = 0
            while i < 10
                and (this._DRI = r = i++, save.Holes[9][floor(max(0, round(this._DRI + -1)))] >= 0):
                this._DN1 = round(361 - 18
                  * round(min(20, save.Holes[8][floor(max(0, this._DRI))] + 6) - 6))
                this._DT1 = str(CustomLists.HolesInfo[22][floor(max(0, min(5, floor((save.Holes[8][r] + 5) / 20))))])
                graphics.setFont(getFont(650))
                graphics.drawString(this._DT1, round(this._DN1
                  - 107), round(150 + -16 * this._DRI))
                graphics.setFont(getFont(109))
                if save.Holes[9][floor(this._DRI)] >= 0:
                    this._DT1 = NotateNumber(save.Holes[9][floor(this._DRI)], "TinyE")
                      + ("/" + NotateNumber(Holes("SedimentMax", this._DRI, 0), "TinyE"))
                elif -1 * save.Holes[9][floor(this._DRI)] > 9999999:
                    this._DT1 = NotateNumber(
                        -1
                        * save.Holes[9][floor(this._DRI)], "TinyE"
                    ) + "_rocks"
                else:
                    this._DT1 = CommaNotation(
                        -1
                        * save.Holes[9][floor(this._DRI)]
                    ) + "_rocks"
                graphics.drawString(
                    this._DT1,
                    round(this._DN1 - 56 - graphics.font.getTextWidth(this._DT1)
                      / Engine.SCALE / 2), round(154
                      + -16 * this._DRI)
                )
            for r in range(10):
                if this._GenINFO[54][r] > 0
                    or this._UIinventory15[44][r].get_rotation() != 0:
                    this._GenINFO[54][r] = max(0, this._GenINFO[54][r] - 6)
                    this._UIinventory15[44][r].set_rotation(Math.sin(0.01745329251994278
                      * this._GenINFO[54][r])
                      * this._GenINFO[54][r] / 1000
                      * 11)
                    this._UIinventory15[45][r].set_rotation(Math.sin(0.01745329251994278
                      * this._GenINFO[54][r])
                      * this._GenINFO[54][r] / 1000
                      * 11)
                if r == 0 and this._GenINFO[53] > -1:
                    this._UIinventory15[45][11].set_rotation(Math.sin(0.01745329251994278
                      * this._GenINFO[54][floor(this._GenINFO[53])])
                      * this._GenINFO[54][floor(this._GenINFO[53])]
                      / 1000 * 11)
        if str(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]) in ["1", "7", "11", "16"]:
            if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 1:
                this._DRI = 0
                graphics.setFont(getFont(244))
            elif save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 7:
                this._DRI = 1
                graphics.setFont(getFont(251))
            elif save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 11:
                this._DRI = 2
                graphics.setFont(getFont(151))
            else:
                this._DRI = 3
                graphics.setFont(getFont(108))
            this._DT1 = str(CustomLists.HolesInfo[24][floor(this._DRI)])
            graphics.drawString(
                this._DT1,
                round(480 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 38
            )
            graphics.setFont(getFont(652))
            this._DT1 = "言" + save.Holes[7][round(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])])]
              + "本"
            graphics.drawString(
                this._DT1,
                round(480 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 122
            )
            graphics.setFont(getFont(650))
            graphics.drawString("\\", 371, 55)
            graphics.setFont(getFont(259))
            this._DT1 = CustomLists.HolesInfo[27][floor(this._DRI)]
              + str(round(save.Holes[11][round(1 + 2 * this._DRI)] + 1))
            graphics.drawString(
                this._DT1,
                round(480 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 64
            )
            if this._DRI == 0:
                graphics.setFont(getFont(322))
            elif this._DRI == 1:
                graphics.setFont(getFont(324))
            elif this._DRI == 2:
                graphics.setFont(getFont(360))
            else:
                graphics.setFont(getFont(564))
            this._DN1 = max(
                0,
                Holes("TotalOreREQ", this._DRI, 0)
                - save.Holes[11][round(2 * this._DRI)]
            )
            this._DT1 = if this._DN1 < 1000000000
                then str(CommaNotation(round(this._DN1)))
                else str(NotateNumber(this._DN1, "Big"))
            graphics.drawString(
                this._DT1,
                round(276 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 117
            )
            AdjustImgInst(
                "width", this._UIinventory15[42][1], 100
                * round(
                    -580
                    * max(
                        min(
                            save.Holes[11][round(2 * this._DRI)]
                            / Holes("TotalOreREQ", this._DRI, 0), 1
                        ), 0
                    )
                )
            )
            graphics.setFont(getFont(675))
            this._DT1 = str(save.Number2Letter[round(1 + 2 * this._DRI)])
            if save.Holes[11][round(2 * this._DRI)] < Holes("TotalOreREQ", this._DRI, 0)
                or save.Holes[11][round(2 * this._DRI)] >= Holes("TotalOreREQ", this._DRI, 0)
                and isMouseDown()
                and IsXYmouseWithinBounds(628, 741, 75, 136) == 1:
                this._DT1 = str(save.Number2Letter[round(2 + 2 * this._DRI)])
            graphics.drawString(this._DT1, 632, 81)
            this._DN1 = Holes("MotherlodeEffBase", this._DRI, 0)
            this._DT1 = CustomLists.HolesInfo[25][floor(this._DRI)]
              + str(NotateNumber(0.25 * this._DN1, "Big"))
            this._DN2 = if this._DRI == 0
                then SkillStats("MiningEfficiency") else if this._DRI == 1
                then SkillStats("CatchingEfficiency") else if this._DRI == 2
                then SkillStats("ChoppinEfficiency")
                else SkillStats("FishingEfficiency")
            if this._DN2 < 0.25 * this._DN1:
                graphics.setFont(getFont(315))
            elif this._DN2 < 10 * this._DN1:
                graphics.setFont(getFont(137))
            else:
                graphics.setFont(getFont(223))
            graphics.drawString(
                this._DT1,
                round(480 - graphics.font.getTextWidth(this._DT1)
                  / Engine.SCALE / 2), 94
            )
```

**Uses:** `AdjustImgInst`, `CommaNotation`, `Companions`, `GamingStatType`, `Holes`, `IsXYmouseWithinBounds`, `NotateNumber`, `SkillStats`, `Trigg`, `charAt`, `doOnUpdate`, `drawString`, `getAnimation`, `getCurrentFrame`, `getLOG`, `getTextWidth`, `getXCenter`, `getY`, `get_alpha`, `get_rotation`, `get_x`, `get_y`, `indexOf`, `linesofText`, `push`, `setFont`, `set_alpha`, `set_rotation`, `split`, `toUpperCase`, `translateToScreen`, `tween`  
**Reads:** `CurrentMap`, `CustomLists`, `DNSM`, `GetPlayersUsernames`, `Holes`, `MenuType2`, `Number2Letter`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `UserInfo`  

### _event_OwlEvent

**Tables:** `GrimoireUpg[*][0]`, `GrimoireUpg[*][3]`, `GrimoireUpg[*][4]`, `UpgradeVault[*][0]`, `UpgradeVault[*][3]`

```python
if this.wrapper.enabled:
    if save.MenuType2 == 72:
        if this._GenINFO[171] == 0
            and (IsXYmouseWithinBounds(187, 835, 0, 540) == 0 and getMouseY() < 470 or IsXYmouseWithinBounds(765, 814, 11, 54) == 1)
            and this._GenINFO[162] != 1:
            runLater(40, this.actor):
                save.MenuType2 = 0
        for n in range(6):
            if n + this._GenINFO[160] < Summoning("VaultUpgUNLOCKED", 0, 0)
                and save.UpgVault[round(n + this._GenINFO[160])] < Summoning("VaultUpgMaxLV", round(n + this._GenINFO[160]), 0)
                and save.Money >= Summoning("VaultUpgCost", round(n + this._GenINFO[160]), 0)
                and IsXYmouseWithinBounds(677, 777, round(77 + 66 * n), round(117 + 66 * n)) == 1:
                save.Money -= Summoning("VaultUpgCost", round(n
                  + this._GenINFO[160]), 0)
                save.UpgVault[round(n + this._GenINFO[160])] = round(save.UpgVault[round(n
                  + this._GenINFO[160])] + 1)
                if save.OptionsListAccount[floor(330 + CustomLists.UpgradeVault[round(n + this._GenINFO[160])][3])] < 0.1:
                    save.OptionsListAccount[floor(330
                      + CustomLists.UpgradeVault[round(n
                      + this._GenINFO[160])][3])] = 0.1
                s = cache.DNSM
                if cache.DNSM.VaultTotLV is set:
                    s = cache.DNSM
                    if cache.DNSM.VaultTotLV is set:
                        deletes.VaultTotLV
                PlaySound("aDing3")
                AdjustImgInst("width", this._UIinventory15[59][n], 130)
                AdjustImgInst("height", this._UIinventory15[59][n], 77)
                GrowImgInstREAL(this._UIinventory15[59][n], 100, 100, 0.9, "Bounce Out")
                this._DRI = n
                s = 0
                while s < 6:
                    s += 1
                    save.DummyPixelType = 10
                    n = Engine.engine
                    save.DummyNumber = -5 + randomInt(-16, 12)
                    createRecycledActor(
                        getActorType(38), 191 + randomInt(-15, 15), 85
                          + 66 * this._DRI + randomInt(-15, 15), 0
                    )
                if save.QuestComplete.Scripticus8 == 0:
                    save.QuestStatus.Scripticus8[2] = Summoning("VaultUpgTotal", 0, 0)
            elif n + this._GenINFO[160] < Summoning("VaultUpgUNLOCKED", 0, 0)
                and IsXYmouseWithinBounds(210, 535, round(55 + 66 * n), round(82 + 66 * n)) == 1:
                if "製" in str(CustomLists.UpgradeVault[round(n + this._GenINFO[160])][0]):
                    if this._GenINFO[166] == round(n + this._GenINFO[160]):
                        this._GenINFO[166] = -1
                    else:
                        this._GenINFO[166] = round(n + this._GenINFO[160])
                else:
                    this._GenINFO[166] = -1
            elif round(n + this._GenINFO[160]) == 19:
                if IsXYmouseWithinBounds(381, 482, round(79 + 66 * n), round(118 + 66 * n)) == 1
                    and "GrasslandsF" != getCurrentSceneName()
                    and not isTransitioning():
                    n = GameModel.get().scenes[111].getID()
                    temp = 0
                    r = 0
                    s = 0
                    if null == temp:
                        temp = 0
                    if null == r:
                        r = 0
                    if null == s:
                        s = 0
                    s = createFadeOut(0.4, s << 16 | r << 8 | temp)
                    o = 0
                    temp = 0
                    r = 0
                    if null == o:
                        o = 0
                    if null == temp:
                        temp = 0
                    if null == r:
                        r = 0
                    switchScene(
                        n, s,
                        createFadeIn(0.4, r << 16 | temp << 8 | o)
                    )
            elif not (round(n + this._GenINFO[160]) != 73
                or IsXYmouseWithinBounds(381, 482, round(79 + 66 * n), round(118 + 66 * n)) != 1
                or "wLavaAhole" == getCurrentSceneName()
                or isTransitioning()):
                n = GameModel.get().scenes[135].getID()
                temp = 0
                r = 0
                s = 0
                if null == r:
                    r = 0
                if null == s:
                    s = 0
                s = createFadeOut(0.4, s << 16 | r << 8 | temp)
                o = 0
                temp = 0
                r = 0
                if null == temp:
                    temp = 0
                if null == r:
                    r = 0
                switchScene(
                    n, s,
                    createFadeIn(0.4, r << 16 | temp << 8 | o)
                )
        this._GenINFO[162] = 0
        this._GenINFO[164] = 20
        this._GenINFO[165] = 20
        if this._GenINFO[171] == 1:
            GrowImgInstREAL(this._UIinventory15[61], 100, 100, 0.25, "Strong Out")
        this._GenINFO[171] = 0
    if save.MenuType2 == 75:
        if IsXYmouseWithinBounds(512, 655, 273, 377) == 1:
            FirebaseStorage.sendPingForRank(0)
            if this._GenINFO[223] == 0:
                this._GenINFO[223] = 1
                this._UIinventory15[70][2].set_alpha(1)
                runLater(30000, this.actor):
                    this._GenINFO[223] = 0
                    this._UIinventory15[70][2].set_alpha(0)
        if IsXYmouseWithinBounds(246, 674, 22, 458) == 0
            and IsXYmouseWithinBounds(9, 65, 142, 209) == 0:
            save.MenuType2 = 0
    if save.MenuType2 == 74:
        if this._GenINFO[221] == 2:
            this._GenINFO[250] = FirebaseStorage.getCompanionGuarantee(501)
            this._GenINFO[221] = 0
            GrowImgInstREAL(this._UIinventory15[69][1], 100, 100, 1.3, "Bounce Out")
        if IsXYmouseWithinBounds(690, 765, 17, 76) == 1:
            save.MenuType2 = 0
        elif IsXYmouseWithinBounds(606, 724, 80, 178) == 1
            and FirebaseStorage.getFreeCompanionRemainingTimeDaily(1000 * save.TimeAway.GlobalTime) <= 0:
            if len(FirebaseStorage.getCompanionInfoMe()) < max(120, FirebaseStorage.getStorage())
                and FirebaseStorage.getCompanionGuarantee(501) != 80:
                this._GenINFO[250] = FirebaseStorage.getCompanionGuarantee(501)
                this._GenINFO[220] = FirebaseStorage.getCompanionInfoMe()
                FirebaseStorage.freeCompanionBox(5)
                this._GenINFO[221] = 1
                GrowImgInstREAL(this._UIinventory15[69][1], 0, 0, 1.9, "none")
                fadeImageTo(this._UIinventory15[69][1], 0, 1.9, Easing.linear)
                runLater(2500, this.actor):
                    if this._GenINFO[221] == 1:
                        this._GenINFO[221] = 1.5
        elif IsXYmouseWithinBounds(800, 900, 55, 170) == 1:
            if len(FirebaseStorage.getCompanionInfoMe()) < max(120, FirebaseStorage.getStorage())
                and this._GenINFO[251] == 0
                and FirebaseStorage.getCompanionGuarantee(501) < 81
                and (FirebaseStorage.getFreeCompanionRemainingTimeDaily(1000 * save.TimeAway.GlobalTime) > 0 or FirebaseStorage.getCompanionGuarantee(501) == 80)
                and round(max(0, FirebaseStorage.getMyStars())) >= 275:
                this._GenINFO[250] = FirebaseStorage.getCompanionGuarantee(501)
                this._GenINFO[220] = FirebaseStorage.getCompanionInfoMe()
                FirebaseStorage.buyCompanionBox(501)
                this._GenINFO[251] = 1
                this._GenINFO[252] = 0
                GrowImgInstREAL(this._UIinventory15[69][6], 0, 0, 1.9, "none")
                fadeImageTo(this._UIinventory15[69][6], 0, 1.9, Easing.linear)
                runLater(2500, this.actor):
                    if this._GenINFO[251] == 1:
                        this._GenINFO[251] = 1.5
        elif IsXYmouseWithinBounds(223, 378, 346, 423) == 1:
            save.MTXpreSelect[3] = "bon_m"
            GemShop(3, -1, -1)
        elif IsXYmouseWithinBounds(402, 554, 346, 423) == 1:
            save.MTXpreSelect[3] = "bon_n"
            GemShop(3, -1, -1)
        elif IsXYmouseWithinBounds(576, 714, 346, 423) == 1:
            save.MTXpreSelect[3] = "bon_o"
            GemShop(3, -1, -1)
        if this._GenINFO[251] == 2:
            this._GenINFO[250] = FirebaseStorage.getCompanionGuarantee(501)
            this._GenINFO[251] = 0
            GrowImgInstREAL(this._UIinventory15[69][6], 100, 100, 1.3, "Bounce Out")
    if save.MenuType2 == 71:
        if (IsXYmouseWithinBounds(187, 835, 0, 540) == 0 and getMouseY() < 470 or IsXYmouseWithinBounds(795, 827, 14, 42) == 1)
            and this._GenINFO[152] != 1:
            runLater(40, this.actor):
                save.MenuType2 = 0
        i = 0
        while i < 8:
            n = i
            i += 1
            if n + this._GenINFO[150] < Summoning("GrimoireUpgUNLOCKED", 0, 0)
                and save.Grimoire[round(n + this._GenINFO[150])] < CustomLists.GrimoireUpg[round(n + this._GenINFO[150])][4]
                and save.OptionsListAccount[round(330 + CustomLists.GrimoireUpg[round(n + this._GenINFO[150])][3])] >= Summoning("GrimoireUpgCost", round(n + this._GenINFO[150]), 0)
                and IsXYmouseWithinBounds(696, 780, round(56 + 51 * n), round(93 + 51 * n)) == 1:
                GrimoireUpg_entry = CustomLists.GrimoireUpg[round(n
                  + this._GenINFO[150])][3]
                save.OptionsListAccount[floor(330
                  + GrimoireUpg_entry)] = save.OptionsListAccount[round(330
                  + GrimoireUpg_entry)] - Summoning("GrimoireUpgCost", round(n
                  + this._GenINFO[150]), 0)
                save.Grimoire[round(n + this._GenINFO[150])] = round(save.Grimoire[round(n
                  + this._GenINFO[150])] + 1)
                save.OptionsListAccount[480] += 1
                if save.OptionsListAccount[floor(330 + GrimoireUpg_entry)] < 0.1:
                    save.OptionsListAccount[floor(330 + GrimoireUpg_entry)] = 0.1
                s = cache.DNSM
                if cache.DNSM.GrimoireTotLV is set:
                    s = cache.DNSM
                    if cache.DNSM.GrimoireTotLV is set:
                        deletes.GrimoireTotLV
            elif n + this._GenINFO[150] < Summoning("GrimoireUpgUNLOCKED", 0, 0)
                and IsXYmouseWithinBounds(250, 650, round(53 + 51 * n), round(78 + 51 * n)) == 1
                and save.Grimoire[round(n + this._GenINFO[150])] < CustomLists.GrimoireUpg[round(n + this._GenINFO[150])][4]:
                if "製" in str(CustomLists.GrimoireUpg[round(n + this._GenINFO[150])][0]):
                    if this._GenINFO[156] == round(n + this._GenINFO[150]):
                        this._GenINFO[156] = -1
                    else:
                        this._GenINFO[156] = round(n + this._GenINFO[150])
                else:
                    this._GenINFO[156] = -1
        this._GenINFO[152] = 0
        this._GenINFO[154] = 55
        this._GenINFO[155] = 55
    if save.MenuType2 == 70:
        if IsXYmouseWithinBounds(886, 960, 40, 120) == 1
            and Thingies("CanExitEventMinigame", this._GenINFO[213], 0) == 1:
            save.MenuType2 = 0
        this._DN1 = this._UIinventory15[53][2].get_x() / Engine.SCALE
        this._DN2 = this._UIinventory15[53][2].get_y() / Engine.SCALE
        if IsXYmouseWithinBounds(655, 711, 83, 130) == 1
            and this._GenINFO[213] == 1
            and this._GenINFO[218] == 0
            and this._GenINFO[212][50] == 1:
            this._GenINFO[218] = 1
            this._TRIGGEREDtext = "i"
            this._customEvent_OwlStuffz()
        if IsXYmouseWithinBounds(655, 711, 83, 130) == 1
            and this._GenINFO[213] == 4
            and this._GenINFO[218] == 0
            and this._GenINFO[255] == 1:
            this._GenINFO[218] = 1
        if IsXYmouseWithinBounds(this._DN1 + 82, this._DN1 + 82 + 97, this._DN2 + 90, this._DN2 + 90 + 40) == 1
            and "Blank" in save.InventoryOrder
            and Thingies("CanExitEventMinigame", this._GenINFO[213], 0) == 1
            and save.OptionsListAccount[325] >= 1:
            save.OptionsListAccount[325] = round(save.OptionsListAccount[325] - 1)
            if this._GenINFO[213] == 0:
                if this._UIinventory15On[53][0] == 1:
                    removeImage(this._UIinventory15[53][0])
                if this._UIinventory15On[53][1] == 1:
                    removeImage(this._UIinventory15[53][1])
                this._UIinventory15[53][0] = addImgInst("EventWheel_0.png")
                GrowImgInstREAL(this._UIinventory15[53][0], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory15[53][0], this.actor, 195, 31, 1)
                this._UIinventory15On[53][0] = 1
                this._UIinventory15[53][1] = addImgInst("WheelPointer.png")
                GrowImgInstREAL(this._UIinventory15[53][1], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory15[53][1], this.actor, 395, -21, 1)
                this._UIinventory15On[53][1] = 1
                this._GenINFO[241] = 0
                this._GenINFO[147] = 1
                this._GenINFO[144] -= 360 * floor(this._GenINFO[144] / 360)
                this._GenINFO[145] = randomFloatBetween(0, 360)
                  + 360 * randomInt(17, 25)
                if save.OptionsListAccount[344] == 1:
                    this._GenINFO[145] = 313.7 + 360 * randomInt(17, 25)
                if save.OptionsListAccount[344] == 37:
                    this._GenINFO[145] = 10 + 360 * randomInt(17, 25)
            if this._GenINFO[213] == 1:
                this._GenINFO[212][50] = 1
                this._GenINFO[217] = []
                this._GenINFO[218] = 0
                for n in range(len(this._UIinventory15[68])):
                    if this._UIinventory15On[68][n] == 1:
                        removeImage(this._UIinventory15[68][n])
                        this._UIinventory15On[68][n] = 0
                this._UIinventory15[68][0] = addImgInst("PrizeCard1.png")
                this._UIinventory15[68][1] = addImgInst("PrizeCard0.png")
                for n in range(25):
                    this._DN4 = randomFloat()
                    this._GenINFO[212][n] = if this._DN4 < 0.0002 then 6 else if this._DN4 < 0.019 then 9 else if this._DN4 < 0.085 then 7 else if this._DN4 < 0.135 then 8 else if this._DN4 < 0.13525 then 5 else if this._DN4 < 0.15 then 4 else if this._DN4 < 0.2 then 3 else if this._DN4 < 0.29 then 2 else if this._DN4 < 0.5 then 1 else 0
                    this._GenINFO[212][round(n + 25)] = 0
                    if save.OptionsListAccount[344] == 1 and n == 13:
                        this._GenINFO[212][n] = 5
                for n in range(25):
                    if this._GenINFO[212][n] == 8
                        and (n % 5 == 4 or this._GenINFO[212][round(max(0, n + 1))] >= 6):
                        this._GenINFO[212][n] = 1
                    this._UIinventory15[68][round(n
                      + 2)] = addImgInst("PrizeCardWin"
                      + this._GenINFO[212][n]
                      + ".png")
                attachImageToActor(this._UIinventory15[68][0], this.actor, 235, 26, 1)
                this._UIinventory15On[68][0] = 1
                for n in range(25):
                    attachImageToActor(this._UIinventory15[68][round(2
                      + n)], this.actor, round(251
                      + 71 * (n - 5 * floor(n / 5))), round(90
                      + 68 * floor(n / 5)), 1)
                    this._UIinventory15On[68][round(2 + n)] = 1
                attachImageToActor(this._UIinventory15[68][1], this.actor, 235, 26, 1)
                this._UIinventory15On[68][1] = 1
                this._GenINFO[212][52] = getExternalImage("PrizeCard0.png").clone()
            if this._GenINFO[213] == 2:
                for n in range(len(this._UIinventory15[68])):
                    if this._UIinventory15On[68][n] == 1:
                        removeImage(this._UIinventory15[68][n])
                        this._UIinventory15On[68][n] = 0
                this._UIinventory15[68] = []
                this._UIinventory15On[68] = []
                for n in range(36):
                    this._UIinventory15[68].push(addImgInst("Event_SumChest0.png"))
                    this._UIinventory15On[68].push(0)
                for n in range(36):
                    this._UIinventory15[68].push(addImgInst("Shadow.png"))
                    this._UIinventory15On[68].push(0)
                this._GenINFO[225] = 0.5
                runLater(2000, this.actor):
                    this._GenINFO[225] = 1
                this._GenINFO[226] = 3
                this._GenINFO[227] = 0
                this._GenINFO[228] = []
                this._GenINFO[229] = []
                for n in range(36):
                    this._GenINFO[228].push(0)
                    this._GenINFO[229].push(0)
                for n in range(36):
                    this._GenINFO[228][n] = ceil(4
                      * pow(randomFloatBetween(0.01, 0.93), 7))
                for n in range(7):
                    this._DN1 = randomInt(0, 35)
                    while this._GenINFO[228][floor(this._DN1)] == 0:
                        this._DN1 = randomInt(0, 35)
                    this._GenINFO[228][floor(this._DN1)] = 0
                if save.OptionsListAccount[344] == 1:
                    this._GenINFO[230] = 1
                else:
                    this._GenINFO[230] = 0
                i = 0
                while i < 36:
                    n = [i++]
                    runLater(40 * n[0], this.actor) with i = n:
                        attachImageToActor(this._UIinventory15[68][round(i[0]
                          + 36)], this.actor, round(240
                          + 61 * (i[0] - 6 * floor(i[0] / 6))), round(76
                          + 60 * floor(i[0] / 6)), 1)
                        this._UIinventory15On[68][round(i[0] + 36)] = 1
                        GrowImgInstREAL(this._UIinventory15[68][i[0]], 1, 1, 1, "OriginCentered")
                        AdjustImgInst("width", this._UIinventory15[68][i[0]], 0)
                        AdjustImgInst("height", this._UIinventory15[68][i[0]], 0)
                        GrowImgInstREAL(this._UIinventory15[68][i[0]], 100, 100, 0.5, "none")
                        this._UIinventory15[68][i[0]].set_alpha(0)
                        attachImageToActor(this._UIinventory15[68][i[0]], this.actor, round(246
                          + 61 * (i[0] - 6 * floor(i[0] / 6))), round(68
                          + 60 * floor(i[0] / 6)), 1)
                        fadeImageTo(this._UIinventory15[68][i[0]], 1, 0.5, Easing.quadOut)
                        this._UIinventory15On[68][i[0]] = 1
                        moveImageTo(this._UIinventory15[68][i[0]], round(246
                          + 61 * (i[0] - 6 * floor(i[0] / 6))), round(78
                          + 60 * floor(i[0] / 6)), 0.5, Easing.quadIn)
            if this._GenINFO[213] == 3:
                this._GenINFO[255] = 1
                for n in range(6):
                    if this._UIinventory15On[81][n] == 1:
                        removeImage(this._UIinventory15[81][n])
                    AdjustImgInst("width", this._UIinventory15[81][n], 0)
                    AdjustImgInst("height", this._UIinventory15[81][n], 0)
                    GrowImgInstREAL(this._UIinventory15[81][n], 100, 100, 1.5, "Back Out")
                    attachImageToActor(this._UIinventory15[81][n], this.actor, round(238
                      + 65 * n), 360, 1)
                    this._UIinventory15[81][n].set_rotation(45)
                    spinImageTo(this._UIinventory15[81][n], 0, 1
                      + 0.3 * n, Easing.elasticOut)
                    this._UIinventory15On[81][n] = 1
                for n in range(round(6 * this._GenINFO[253])):
                    if this._UIinventory15On[81][round(n + 6)] == 1:
                        removeImage(this._UIinventory15[81][round(n + 6)])
                    this._UIinventory15[81][round(n
                      + 6)] = addImgInst("Event_CoinSlot1.png")
                    attachImageToActor(this._UIinventory15[81][round(n
                      + 6)], this.actor, round(65
                      * floor(n / this._GenINFO[253])
                      + (15 * (n - this._GenINFO[253] * floor(n / this._GenINFO[253]))
                      - 7.5 * this._GenINFO[253])
                      + 271), 420, 1)
                    this._UIinventory15On[81][round(n + 6)] = 1
                this._GenINFO[257] = []
                this._GenINFO[257].push(0)
                this._GenINFO[257].push(0)
                this._GenINFO[257].push(0)
                this._GenINFO[257].push(0)
                this._GenINFO[257].push(0)
                this._GenINFO[257].push(0)
                this._GenINFO[258] = []
                this._GenINFO[258].push(0)
                this._GenINFO[258].push(0)
                this._GenINFO[258].push(0)
                this._GenINFO[258].push(0)
                this._GenINFO[258].push(0)
                this._GenINFO[258].push(0)
                for n in range(len(this._GenINFO[254])):
                    removeImage(this._GenINFO[254][n][0])
                this._GenINFO[254] = []
                this._DL2 = []
                this._DL2.push(0)
                this._DL2.push(0)
                this._DL2.push(0)
                this._DL2.push(0)
                this._DL2.push(0)
                this._DL2.push(0)
                this._DN4 = 1
                this._DN3 = 6
                while this._DN4 == 1 or this._DN3 > 0:
                    this._DL1 = []
                    this._DL1.push(addImgInst("Event_Coin.png"))
                    GrowImgInstREAL(this._DL1[0], 1, 1, 1, "OriginCentered")
                    this._DL1.push(max(0, min(5, floor(6 * pow(randomFloat(), 2.7) + 5 * floor(randomInt(0, 9) / 9)))))
                    i = 0
                    while i < 8:
                        n = i
                        i += 1
                        if n % 2 == 0:
                            this._DL1.push(round(max(0, min(4, round(this._DL1[round(1 + n)] + randomInt(-1, 0))))))
                        elif n == 7
                            and randomFloat() < 0.17
                            and (this._DL1[round(1 + n)] == 1 or this._DL1[round(1 + n)] == 4):
                            this._DL1.push(round(max(0, min(5, this._DL1[round(1 + n)] + 1))))
                        elif n == 7
                            and (randomFloat() < 0.33 and this._DL1[round(1 + n)] == 3 or randomFloat() < 0.17 and this._DL1[round(1 + n)] == 0):
                            this._DL1.push(round(max(0, min(5, this._DL1[round(1 + n)]))))
                        else:
                            this._DL1.push(round(max(0, min(5, this._DL1[round(1 + n)] + randomInt(0, 1)))))
                    if save.OptionsListAccount[344] == 1:
                        this._DL1[1] = 5
                        this._DL1[2] = 4
                        this._DL1[3] = 5
                        this._DL1[4] = 4
                        this._DL1[5] = 5
                        this._DL1[6] = 4
                        this._DL1[7] = 5
                        this._DL1[8] = 4
                        this._DL1[9] = 5
                    this._DL1.push(-1)
                    this._DL1.push(0)
                    this._DL1.push(0)
                    this._DL1.push(0)
                    this._DL2[floor(this._DL1[9])] = round(this._DL2[floor(this._DL1[9])]
                      + 1)
                    this._GenINFO[254].push(this._DL1)
                    if round(this._DL2[floor(this._DL1[9])]) >= this._GenINFO[253]:
                        this._DN4 = 0
                    if this._DN4 == 0:
                        this._DN3 -= 1
                i = 0
                while i < len(this._GenINFO[254]):
                    n = [i++]
                    runLater(1000 * (0.8 * n[0]
                      + randomFloatBetween(0.1, 0.7)), this.actor) with t = n:
                        if this._GenINFO[255] == 1:
                            this._GenINFO[254][t[0]][11] = round(257
                              + 65 * this._GenINFO[254][t[0]][1])
                            this._GenINFO[254][t[0]][12] = 80
                            AdjustImgInst("width", this._GenINFO[254][t[0]][0], 0)
                            AdjustImgInst("height", this._GenINFO[254][t[0]][0], 0)
                            attachImageToActor(this._GenINFO[254][t[0]][0], this.actor, floor(this._GenINFO[254][t[0]][11]), floor(this._GenINFO[254][t[0]][12]), 1)
                            GrowImgInstREAL(this._GenINFO[254][t[0]][0], 100, 100, 0.25, "Back Out")
                            this._GenINFO[254][t[0]][10] = this._GenINFO[256][4]
            if this._GenINFO[213] == 4:
                this._GenINFO[218] = 0
                this._GenINFO[255] = 1
                this._GenINFO[271] = []
                this._GenINFO[226] = 2
                for n in range(len(this._UIinventory15[81])):
                    if this._UIinventory15On[81][n] == 1:
                        removeImage(this._UIinventory15[81][n])
                        this._UIinventory15On[81][n] = 0
                this._DN4 = randomInt(0, 51)
                while this._DN4 in this._GenINFO[271]:
                    this._DN4 = randomInt(0, 51)
                this._GenINFO[271].push(this._DN4)
                attachImageToActor(this._UIinventory15[81][floor(this._DN4)], this.actor, 380, 50, 1)
                this._UIinventory15On[81][floor(this._DN4)] = 1
                this._UIinventory15[81][floor(this._DN4)].set_alpha(0)
                this._UIinventory15[81][floor(this._DN4)].set_rotation(randomInt(-150, -120))
                spinImageTo(this._UIinventory15[81][floor(this._DN4)], 0, 0.5, Easing.quadOut)
                moveImageTo(this._UIinventory15[81][floor(this._DN4)], 380, 165, 0.7, Easing.quadOut)
                fadeImageTo(this._UIinventory15[81][floor(this._DN4)], 1, 0.2, Easing.quadOut)
                if save.OptionsListAccount[344] == 1:
                    for index in range(33):
                        runLater(30 * index, this.actor):
                            this._DN4 = randomInt(0, 51)
                            while this._DN4 in this._GenINFO[271]:
                                this._DN4 = randomInt(0, 51)
                            this._GenINFO[271].push(this._DN4)
                            attachImageToActor(this._UIinventory15[81][floor(this._DN4)], this.actor, 380, 50, 1)
                            this._UIinventory15On[81][floor(this._DN4)] = 1
                            this._UIinventory15[81][floor(this._DN4)].set_alpha(0)
                            this._UIinventory15[81][floor(this._DN4)].set_rotation(randomInt(-150, -120))
                            spinImageTo(this._UIinventory15[81][floor(this._DN4)], randomInt(-20, 20), 0.5, Easing.quadOut)
                            moveImageTo(this._UIinventory15[81][floor(this._DN4)], 380, 165, 0.7, Easing.quadOut)
                            fadeImageTo(this._UIinventory15[81][floor(this._DN4)], 1, 0.2, Easing.quadOut)
            save.OptionsListAccount[344] = round(save.OptionsListAccount[344] - 1)
            SaveGamee()
        if this._GenINFO[213] == 2
            and this._GenINFO[225] == 1
            and round(this._GenINFO[226]) > 0
            and IsXYmouseWithinBounds(248, 601, 96, 429) == 1:
            this._DN1 = max(
                0,
                min(
                    35,
                    floor((getMouseX() - 244) / 61) + 6
                    * floor((getMouseY() - 83) / 60)
                )
            )
            if this._GenINFO[229][floor(this._DN1)] != 1:
                removeImage(this._UIinventory15[68][floor(this._DN1)])
                this._UIinventory15[68][floor(this._DN1)] = addImgInst("Event_SumChest1.png")
                this._GenINFO[229][floor(this._DN1)] = 1
                GrowImgInstREAL(this._UIinventory15[68][floor(this._DN1)], 1, 1, 1, "OriginCentered")
                attachImageToActor(this._UIinventory15[68][floor(this._DN1)], this.actor, round(246
                  + 61 * (this._DN1 - 6 * floor(this._DN1 / 6))), round(78
                  + 60 * floor(this._DN1 / 6)), 1)
                AdjustImgInst("width", this._UIinventory15[68][floor(this._DN1)], 50)
                AdjustImgInst("height", this._UIinventory15[68][floor(this._DN1)], 50)
                GrowImgInstREAL(this._UIinventory15[68][floor(this._DN1)], 100, 100, 1.5, "Bounce Out")
                fadeImageTo(this._UIinventory15[68][floor(this._DN1)], 0, 1, Easing.linear)
                if this._GenINFO[226] == 1
                    and this._GenINFO[227] < 4
                    and this._GenINFO[228][floor(this._DN1)] == 0:
                    this._GenINFO[228][floor(this._DN1)] = 1
                if this._GenINFO[230] == 1
                    and this._GenINFO[226] == 1
                    and this._GenINFO[227] < 27:
                    this._GenINFO[228][floor(this._DN1)] = 4
                PlaySound("aChestopen2")
                if this._GenINFO[228][floor(this._DN1)] == 0:
                    this._GenINFO[226] = round(this._GenINFO[226] - 1)
                    this._UIinventory15[68].push(addImgInst("Event_SumSk.png"))
                    GrowImgInstREAL(this._UIinventory15[68][round(len(this._UIinventory15[68])
                      - 1)], 0, 0, 0, "OriginCentered")
                    AdjustImgInst("width", this._UIinventory15[68][round(len(this._UIinventory15[68])
                      - 1)], 0)
                    AdjustImgInst("height", this._UIinventory15[68][round(len(this._UIinventory15[68])
                      - 1)], 0)
                    attachImageToActor(this._UIinventory15[68][round(len(this._UIinventory15[68])
                      - 1)], this.actor, round(251
                      + 61 * (this._DN1 - 6 * floor(this._DN1 / 6))), round(85
                      + 60 * floor(this._DN1 / 6)), 1)
                    GrowImgInstREAL(this._UIinventory15[68][round(len(this._UIinventory15[68])
                      - 1)], 100, 100, 1, "Back Out")
                    this._UIinventory15[68][round(len(this._UIinventory15[68])
                      - 1)].set_rotation(-80)
                    spinImageTo(this._UIinventory15[68][round(len(this._UIinventory15[68])
                      - 1)], 0, 1, Easing.elasticOut)
                    moveImageBy(this._UIinventory15[68][round(len(this._UIinventory15[68])
                      - 1)], 0, 15, 0.8, Easing.backIn)
                    this._UIinventory15On[68].push(1)
                else:
                    this._GenINFO[227] = round(this._GenINFO[227]
                      + round(this._GenINFO[228][floor(this._DN1)]))
                    this._DT3 = "1;0,1;1,0,2;0,1,2,2;"
                    this._DL1 = []
                    this._DL1.push("10,23;")
                    this._DL1.push("-3,30;22,19;")
                    this._DL1.push("-2,36;21,24;2,15;")
                    this._DL1.push("-2,29;22,18;-3,10;29,42;")
                    for index2 in range(round(this._GenINFO[228][floor(this._DN1)])):
                        this._UIinventory15[68].push(addImgInst("Event_SumG.png"))
                        GrowImgInstREAL(this._UIinventory15[68][round(len(this._UIinventory15[68])
                          - 1)], 0, 0, 0, "OriginCentered")
                        AdjustImgInst("width", this._UIinventory15[68][round(len(this._UIinventory15[68])
                          - 1)], 0)
                        AdjustImgInst("height", this._UIinventory15[68][round(len(this._UIinventory15[68])
                          - 1)], 0)
                        attachImageToActor(this._UIinventory15[68][round(len(this._UIinventory15[68])
                          - 1)], this.actor, round(251
                          + 61 * (this._DN1 - 6 * floor(this._DN1 / 6))), round(60
                          * floor(this._DN1 / 6)
                          + 10 + 72), 1)
                        moveImageBy(this._UIinventory15[68][round(len(this._UIinventory15[68])
                          - 1)], 0, 15 + -6 * index2, 0.8
                          + 0.09 * index2, Easing.backIn)
                        GrowImgInstREAL(this._UIinventory15[68][round(len(this._UIinventory15[68])
                          - 1)], 100, 100, 0.3 + 0.1
                          * index2, "None")
                        this._UIinventory15On[68].push(1)
                        runLater(1000 * (0.8 + 0.09 * index2), this.actor):
                            PlaySound("aBlingS")
            if round(this._GenINFO[226]) <= 0:
                this._TRIGGEREDtext = "j"
                this._customEvent_OwlStuffz()
                for index3 in range(36):
                    if this._GenINFO[229][index3] == 0:
                        moveImageBy(this._UIinventory15[68][index3], randomInt(50, 75)
                          * pow(-1, randomInt(1, 2)), 0, 1.5, Easing.backIn)
                        moveImageBy(this._UIinventory15[68][index3], 0, randomInt(100, 200), 1.5, Easing.backIn)
                        fadeImageTo(this._UIinventory15[68][index3], 0, randomFloatBetween(1, 1.5), Easing.linear)
                        spinImageBy(this._UIinventory15[68][index3], randomInt(720, 1080)
                          * pow(-1, randomInt(1, 2)), 1.5, Easing.linear)
                        fadeImageTo(this._UIinventory15[68][round(index3
                          + 36)], 0, 0.3, Easing.linear)
        if this._GenINFO[213] == 4
            and this._GenINFO[255] == 1
            and this._GenINFO[218] == 0
            and len(this._GenINFO[271]) < 52:
            this._DN3 = -1
            if IsXYmouseWithinBounds(258, 411, 350, 420) == 1
                and floor(this._GenINFO[271][round(round(len(this._GenINFO[271]) - 1))] / 4) < 12:
                this._DN3 = 0
            if IsXYmouseWithinBounds(428, 568, 350, 420) == 1
                and floor(this._GenINFO[271][round(round(len(this._GenINFO[271]) - 1))] / 4) > 0:
                this._DN3 = 1
            if this._DN3 != -1:
                this._TRIGGEREDtext = "DealCard"
                this._customEvent_EventStuffz2()
        if this._UIinventory15[53][4].get_y() / Engine.SCALE > -12
            and save.OptionsListAccount[325] == 0
            and save.OptionsListAccount[326] == 0:
            if IsXYmouseWithinBounds(11, 216, 165, 215) == 1:
                if getMouseX() < 60:
                    this._GenINFO[148] = 0
                elif getMouseX() < 110:
                    this._GenINFO[148] = 1
                elif getMouseX() < 160:
                    this._GenINFO[148] = 2
                else:
                    this._GenINFO[148] = 3
            elif IsXYmouseWithinBounds(145, 215, 231, 270) == 1
                and save.OptionsListAccount[326] == 0:
                if this._GenINFO[148] == 0 and save.GemsOwned >= 600:
                    save.OptionsListAccount[325] = round(save.OptionsListAccount[325]
                      + 2)
                    save.GemsOwned = round(save.GemsOwned - 600)
                    save.OptionsListAccount[326] = 1
                elif this._GenINFO[148] == 1 and save.GemsOwned >= 1200:
                    save.OptionsListAccount[325] = round(save.OptionsListAccount[325]
                      + 5)
                    save.GemsOwned = round(save.GemsOwned - 1200)
                    save.OptionsListAccount[326] = 1
                elif this._GenINFO[148] == 2 and save.GemsOwned >= 1800:
                    save.OptionsListAccount[325] = round(save.OptionsListAccount[325]
                      + 10)
                    save.GemsOwned = round(save.GemsOwned - 1800)
                    save.OptionsListAccount[326] = 1
                elif this._GenINFO[148] == 3 and save.GemsOwned >= 3500:
                    save.OptionsListAccount[325] = round(save.OptionsListAccount[325]
                      + 20)
                    save.GemsOwned = round(save.GemsOwned - 3500)
                    save.OptionsListAccount[326] = 1
                this._GenINFO[148] = -1
        if this._GenINFO[259] == 1
            and this._UIinventory15[53][4].get_y() / Engine.SCALE > -12
            and this._GenINFO[264] == 0
            and IsXYmouseWithinBounds(122, 190, 374, 409) == 1
            and round(max(0, FirebaseStorage.getMyStars())) >= this._GenINFO[263]:
            this._GenINFO[266] = round(max(0, FirebaseStorage.getMyStars()))
            FirebaseStorage.buyCompanionBox(601)
            this._GenINFO[264] = 0.5
            this._GenINFO[265] = FirebaseStorage.getCompanionInfoMe()
    this._GenINFO[8] = 0
    this._GenINFO[19] = 0
```

**Uses:** `AdjustImgInst`, `GemShop`, `GrowImgInstREAL`, `IsXYmouseWithinBounds`, `PlaySound`, `SaveGamee`, `Summoning`, `Thingies`, `_customEvent_EventStuffz2`, `_customEvent_OwlStuffz`, `addImgInst`, `clone`, `getID`, `get_x`, `get_y`, `push`, `set_alpha`, `set_rotation`  
**Reads:** `CustomLists`, `DNSM`, `DummyNumber`, `DummyPixelType`, `GemsOwned`, `Grimoire`, `InventoryOrder`, `MTXpreSelect`, `MenuType2`, `Money`, `OptionsListAccount`, `QuestComplete`, `QuestStatus`, `TimeAway`, `UpgVault`  

### _event_caverns03

**Tables:** `HolesInfo[23][*]`, `HolesInfo[26][0]`, `HolesInfo[26][1]`, `HolesInfo[26][2]`, `HolesInfo[30][*]`

```python
UserInfo_entry = save.UserInfo[0]
if this.wrapper.enabled and save.CurrentMap == 216:
    i = save.OtherPlayers
    s = str(UserInfo_entry)
    if i[s].getY() > 500
        and this._GenINFO[55] == 0
        and save.OptionsList[18] == 0
        and (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
        and save.PlayerHP > 0
        and (save.MenuType2 == 0 or save.MenuType2 == 69):
        this._DN4 = save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)]
        if IsXYmouseWithinBounds(70, 142, 440, 493) == 1:
            if getMouseX() < 116:
                if save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] != 0:
                    save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] = round(this._DN4
                      - 1)
            elif save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] < Holes("CavernsOwned", 0, 0) - 1:
                save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] = round(this._DN4
                  + 1)
        if IsXYmouseWithinBounds(143, 771, 438, 476) == 1:
            this._DN1 = floor((getMouseX() - 143) / 21)
            if save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] != this._DN1
                and this._DN1 < Holes("CavernsOwned", 0, 0):
                save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] = this._DN1
        if save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] != this._DN4:
            this._TRIGGEREDtext = "b"
            this._customEvent_HoleStuffz()
            this._TRIGGEREDtext = "a"
            this._customEvent_CavernStuffz()
            save.MenuType2 = 0
            if "Nothing" != save.AFKtarget:
                i = save.OtherPlayers
                i[str(UserInfo_entry)].ActorEvents_20._TargetEnemy = null
                save.AFKtarget = "Nothing"
                Player("actor")[0].setXVelocity(0)
                Player("actor")[0].setAnimation("0")
            this._TRIGGEREDtext = "h"
            this._customEvent_CavernStuffz2()
        if save.MenuType2 == 69:
            if save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 0:
                if IsXYmouseWithinBounds(0, 960, 305, 540) == 1:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz()
                    save.MenuType2 = 0
                else:
                    if this._GenINFO[53] != -1:
                        if not (IsXYmouseWithinBounds(546, 585, 204, 243) != 1
                            or save.Holes[9][floor(save.Holes[10][floor(this._GenINFO[53])])] < 0
                            or save.Holes[10][floor(this._GenINFO[53])] == 9):
                            save.Holes[10][floor(this._GenINFO[53])] = round(save.Holes[10][floor(this._GenINFO[53])]
                              + 1)
                        if IsXYmouseWithinBounds(546, 585, 244, 275) == 1
                            and save.Holes[10][floor(this._GenINFO[53])] != 0:
                            save.Holes[10][floor(this._GenINFO[53])] = round(save.Holes[10][floor(this._GenINFO[53])]
                              - 1)
                        this._TRIGGEREDtext = "c"
                        this._customEvent_CavernStuffz()
                    if IsXYmouseWithinBounds(440, 580, 210, 260) == 1
                        and this._GenINFO[53] == -1:
                        if getMouseX() < 502:
                            if Holes("CanWeAfford_Well", 0, 0) == 1:
                                save.Holes[9][0] -= Holes("WellOpal_cost", 0, 0)
                                save.Holes[11][9] = round(save.Holes[11][9] + 1)
                                save.Holes[7][0] = round(save.Holes[7][0] + 1)
                                this._DN1 = Holes("createOpal", 480, 365)
                        elif Holes("B_UPG", 12, 1) == 1:
                            if save.Holes[11][10] == 0:
                                save.Holes[11][10] = 1
                            else:
                                save.Holes[11][10] = 0
                    if not (IsXYmouseWithinBounds(24, 360, 170, 290) != 1
                        and IsXYmouseWithinBounds(600, 934, 170, 290) != 1):
                        if getMouseX() < 500:
                            this._DN1 = round(2 * (4 - floor((getMouseX() - 14) / 70)))
                        else:
                            this._DN1 = round(2 * floor((getMouseX() - 594) / 70) + 1)
                        if this._DN1 < Holes("BucketsOwned", 0, 0):
                            this._GenINFO[53] = if this._DN1 == this._GenINFO[53] then -1 else this._DN1
                            this._GenINFO[54][floor(this._GenINFO[53])] = 720
                        else:
                            this._TRIGGEREDtext = "a"
                            this._customEvent_CavernStuffz()
                            save.MenuType2 = 0
                    if this._GenINFO[53] != -1:
                        if IsXYmouseWithinBounds(378, 443, 155, 198) == 1
                            and (this._GenINFO[53] % 2 != 0 or Holes("BucketsOwned", 0, 0) > this._GenINFO[53] + 2):
                            if this._GenINFO[53] == 1:
                                this._GenINFO[53] -= 1
                            elif this._GenINFO[53] % 2 == 0:
                                this._GenINFO[53] += 2
                            else:
                                this._GenINFO[53] -= 2
                            this._GenINFO[54][floor(this._GenINFO[53])] = 720
                        if not (IsXYmouseWithinBounds(514, 579, 155, 198) != 1
                            or this._GenINFO[53] == 0
                            and Holes("BucketsOwned", 0, 0) == 1
                            or not (this._GenINFO[53] % 2 != 1 or Holes("BucketsOwned", 0, 0) > this._GenINFO[53] + 2)):
                            if this._GenINFO[53] == 0:
                                this._GenINFO[53] += 1
                            elif this._GenINFO[53] % 2 == 1:
                                this._GenINFO[53] += 2
                            else:
                                this._GenINFO[53] -= 2
                            this._GenINFO[54][floor(this._GenINFO[53])] = 720
                    if this._GenINFO[53] != this._GenINFO[67]:
                        this._GenINFO[67] = this._GenINFO[53]
                        if this._GenINFO[53] != -1:
                            this._UIinventory15[45][11].set_alpha(0)
                            fadeImageTo(this._UIinventory15[45][11], 1, 0.33, Easing.expoOut)
                            setXForImage(this._UIinventory15[45][11], round(432
                              + 150 * pow(-1, (this._GenINFO[53] + 1) % 2)
                              + 70 * floor(this._GenINFO[53] / 2)
                              * pow(-1, (this._GenINFO[53] + 1) % 2)))
                        else:
                            fadeImageTo(this._UIinventory15[45][11], 0, 0.25, Easing.linear)
            if str(save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)]) in ["1", "7", "11", "16"]:
                if IsXYmouseWithinBounds(186, 773, 0, 189) == 0
                    and IsXYmouseWithinBounds(351, 600, 187, 409) == 0:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz()
                    save.MenuType2 = 0
                elif IsXYmouseWithinBounds(628, 741, 75, 136) == 1
                    and save.Holes[11][round(2 * this._DRI)] >= Holes("TotalOreREQ", this._DRI, 0):
                    if save.OptionsListAccount[318] >= 6:
                        if save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 7:
                            save.DummyText3 = "KillDialogueEarly"
                            save.DummyNumber = 10
                            s = str(DialogueETC("Undying_Hive", "I_stand_in_solidarity_with_my_fellow_skilling_caverns..._no_more_for_today!", getScreenX()
                              + 600, getScreenY() + 280))
                        elif save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 11:
                            save.DummyText3 = "KillDialogueEarly"
                            save.DummyNumber = 10
                            s = str(DialogueETC("Evertree", "That's_enough!_Myself,_the_hive_AND_the_motherlode_all_agree_that_you've_whittled_enough_of_my_trunk_today!_Try_again_tomorrow...", getScreenX()
                              + 600, getScreenY() + 280))
                        elif save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 16:
                            save.DummyText3 = "KillDialogueEarly"
                            save.DummyNumber = 10
                            s = str(DialogueETC("Trench", "Keep_casting_deeper_and_I_won't_be_so_bottomless..._give_me_some_time!_Please,_come_back_tomorrow!", getScreenX()
                              + 600, getScreenY() + 280))
                        else:
                            save.DummyText3 = "KillDialogueEarly"
                            save.DummyNumber = 10
                            s = str(DialogueETC("Motherlode", "Please,_no_more!_At_least_give_me_a_day_to_recover,_just_a_day..._come_back_tomorrow!", getScreenX()
                              + 600, getScreenY() + 280))
                        save.DummyText = s
                    else:
                        save.OptionsListAccount[318] = round(save.OptionsListAccount[318]
                          + 1)
                        if save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 1:
                            this._DRI = 0
                        elif save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 7:
                            this._DRI = 1
                        elif save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 11:
                            this._DRI = 2
                        else:
                            this._DRI = 3
                        s = 0
                        i = getActorsOfType(getActorType(44))
                        while s < len(i):
                            r = i[s]
                            s += 1
                            if not (null == r or r.dead or r.recycled):
                                if "Motherlode" == r.ActorEvents_44._DropType
                                    or "Bug14" == r.ActorEvents_44._DropType
                                    or "MotherlodeTREE" == r.ActorEvents_44._DropType
                                    or "Fish14" == r.ActorEvents_44._DropType:
                                    recycleActor(r)
                        save.Holes[11][round(2 * this._DRI)] = 0
                        save.Holes[11][round(1
                          + 2 * this._DRI)] = round(save.Holes[11][round(1
                          + 2 * this._DRI)] + 1)
                        i = save.MonsterDefinitionsGET
                        i = i[str(CustomLists.HolesInfo[26][0])]
                        i.Defence = Holes("MotherlodeEffBase", 0, 0)
                        i = save.MonsterDefinitionsGET
                        i = i[str(CustomLists.HolesInfo[26][1])]
                        i.Defence = Holes("MotherlodeEffBase", 1, 0)
                        i = save.MonsterDefinitionsGET
                        i = i[str(CustomLists.HolesInfo[26][2])]
                        i.Defence = Holes("MotherlodeEffBase", 2, 0)
                        i = save.MonsterDefinitionsGET.MotherlodeFISH
                        i.Defence = Holes("MotherlodeEffBase", 3, 0) / 4
                        CustomMaps.FishPools.MotherlodeFISH[3][0] = Holes("MotherlodeEffBase", 3, 0)
                          / 4
                        CustomMaps.FishPools.MotherlodeFISH[3][1] = Holes("MotherlodeEffBase", 3, 0)
                          / 4 + 100
                        CustomMaps.FishPools.MotherlodeFISH[3][2] = Holes("MotherlodeEffBase", 3, 0)
                          / 4 + 200
                        startShakingScreen(0.004, 0.5)
                        runLater(500, this.actor):
                            startShakingScreen(0.002, 0.2)
                        for r in range(len(this._UIinventory15[43])):
                            if this._UIinventory15On[43][r] == 1:
                                removeImage(this._UIinventory15[43][r])
                        this._UIinventory15[43] = []
                        this._UIinventory15On[43] = []
                        for r in range(25):
                            this._UIinventory15[43].push(addImgInst("HoleMineP"
                              + (2 * this._DRI + randomInt(0, 1))
                              + ".png"))
                            this._UIinventory15On[43].push(1)
                            this._DN1 = randomInt(0, 360)
                            if this._DRI == 3:
                                attachImageToActor(
                                    this._UIinventory15[43][r], this.actor,
                                    round(472 + 100 * Math.cos(0.01745329251994278
                                      * this._DN1)),
                                    round(384 + 10 * Math.sin(0.01745329251994278
                                      * this._DN1)), 1
                                )
                            else:
                                attachImageToActor(
                                    this._UIinventory15[43][r], this.actor,
                                    round(460 + Math.cos(0.01745329251994278
                                      * this._DN1) * (4 * r
                                      + 3)),
                                    round(285 + Math.sin(0.01745329251994278
                                      * this._DN1) * (4 * r
                                      + 3)), 1
                                )
                            GrowImgInstREAL(this._UIinventory15[43][r], 1, 1, 1, "OriginCentered")
                            AdjustImgInst("width", this._UIinventory15[43][r], 25
                              * randomInt(4, 7))
                            AdjustImgInst("height", this._UIinventory15[43][r], 25
                              * randomInt(4, 7))
                            this._UIinventory15[43][r].set_rotation(randomInt(0, 360))
                            if this._DRI == 3:
                                spinImageBy(this._UIinventory15[43][r], 90
                                  * randomInt(2, 3), 2, Easing.linear)
                                moveImageBy(this._UIinventory15[43][r], randomInt(-200, 200), randomInt(-300, -100), randomInt(2, 3), Easing.quadOut)
                            else:
                                spinImageBy(this._UIinventory15[43][r], 90
                                  * randomInt(18, 32), 2, Easing.linear)
                                moveImageBy(this._UIinventory15[43][r], randomInt(-200, 200), randomInt(-200, 200), randomInt(3, 5), Easing.linear)
                            fadeImageTo(this._UIinventory15[43][r], 0, randomFloatBetween(1.1, 1.6), Easing.expoIn)
                        save.Holes[7][floor(save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)])] = round(save.Holes[7][floor(save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)])]
                          + 1)
                        this._DN1 = Holes("createOpal", 480, 275)
            if save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 2:
                if IsXYmouseWithinBounds(200, 757, 13, 197) == 0:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz()
                    save.MenuType2 = 0
                else:
                    this._DN1 = 1
                    i = floor(Holes("AmpStonesOwned", 0, 0))
                    for index in range(i):
                        if this._UIinventory15On[43][index] == 1
                            and IsXYmouseWithinBounds(round(414 + 40 * index), round(460 + 40 * index), round(56 + -11.5 * pow(-1, index)), round(102 + -11.5 * pow(-1, index))) == 1:
                            if this._GenINFO[56] == index and this._GenINFO[57] > 60:
                                this._UIinventory15[43][index].set_rotation(45)
                                spinImageTo(this._UIinventory15[43][index], 0, 1, Easing.elasticOut)
                                save.Holes[12][index] = 0
                            elif this._GenINFO[58] != index:
                                this._GenINFO[58] = index
                                setXForImage(this._UIinventory15[42][1], round(403
                                  + 40 * index))
                                setYForImage(this._UIinventory15[42][1], round(52
                                  + -11.5 * pow(-1, index)))
                            elif save.Holes[12][index] < Holes("AmpStoneMAX", index, 0):
                                AdjustImgInst("width", this._UIinventory15[43][index], 70)
                                AdjustImgInst("height", this._UIinventory15[43][index], 70)
                                GrowImgInstREAL(this._UIinventory15[43][index], 100, 100, 1, "Bounce Out")
                                save.Holes[12][index] += 1
                            this._DN1 = 0
                            break
                    if this._DN1 == 1:
                        this._GenINFO[58] = -1
                        setYForImage(this._UIinventory15[42][1], -120)
                        if IsXYmouseWithinBounds(240, 387, 95, 165) == 1:
                            if Holes("StudyBolaiaBonuses", 2, 99) == 1:
                                this._GenINFO[184] = 1
                            this._GenINFO[185] = 0
                            this._GenINFO[55] = 1
                            this._Score = 0
                            this._GenINFO[130] = 0
                            this._GenINFO[59] = 0
                            this._GenINFO[60] = 0
                            this._GenINFO[61] = 0
                            this._GenINFO[62] = 0
                            this._GenINFO[63] = 0
                            this._GenINFO[59] = min(Holes("FearMAX", 0, 0)
                              - 1, Holes("FearMAX", 0, 0)
                              * (Holes("AmpDebuff", 6, 0) / 100))
                            i = save.MonsterDefinitionsGET.caveA
                            i.Defence = 0.6666666666666666 * Holes("AmpDebuff", 1, 0)
                            save.MonsterDefinitionsGET.caveA.Damages[0] = Holes("AmpDebuff", 0, 0)
                            this._TRIGGEREDtext = "a"
                            this._customEvent_CavernStuffz()
                            save.MenuType2 = 0
                            if len(this._UIinventory15[46]) == 1:
                                this._UIinventory15[46][0] = addImgInst("HoleFightBarBG.png")
                                this._UIinventory15[46].push(addImgInst("HoleFightBarF.png"))
                                this._UIinventory15On[46].push(0)
                            attachImageToActor(
                                this._UIinventory15[46][0],
                                save.OriginPixelActor[6], 312, 637, 1
                            )
                            this._UIinventory15On[46][0] = 1
                            attachImageToActor(
                                this._UIinventory15[46][1],
                                save.OriginPixelActor[6], 633, 644, 1
                            )
                            this._UIinventory15On[46][1] = 1
                            AdjustImgInst("width", this._UIinventory15[46][1], 0)
                            this._UIinventory15[46][0].set_alpha(0)
                            this._UIinventory15[46][1].set_alpha(0)
                            fadeImageTo(this._UIinventory15[46][0], 1, 0.82, Easing.expoOut)
                            fadeImageTo(this._UIinventory15[46][1], 1, 0.82, Easing.expoOut)
                            moveImageTo(this._UIinventory15[46][0], 312, 612, 0.8, Easing.quadOut)
                            moveImageTo(this._UIinventory15[46][1], 633, 619, 0.8, Easing.quadOut)
                this._GenINFO[56] = -1
                this._GenINFO[57] = -1
            if str(save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)]) in ["3", "9", "12", "18"]:
                if IsXYmouseWithinBounds(348, 603, 182, 334) == 1 or getMouseY() > 330:
                    this._GenINFO[74] = ""
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz()
                    save.MenuType2 = 0
                else:
                    if save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 3:
                        this._DRI = 0
                    elif save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 9:
                        this._DRI = 1
                    elif save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)] == 12:
                        this._DRI = 2
                    else:
                        this._DRI = 3
                    if IsXYmouseWithinBounds(373, 495, 80, 140) == 1
                        or IsXYmouseWithinBounds(0, 60, 0, 60) == 1
                        and this._DRI == 2:
                        this._GenINFO[74] = ""
                        if Holes("MonumentRewardMulti", this._DRI, 0) >= 1:
                            if this._DRI == 0:
                                this._GenINFO[127] = 0
                                this._GenINFO[55] = 1
                                this._GenINFO[85] = Holes("MonumentRewardMulti", this._DRI, 0)
                                save.Holes[11][round(11 + this._DRI)] = 0
                                this._GenINFO[76] = 0
                                this._GenINFO[77] = 0
                                this._GenINFO[78] = 0
                                this._GenINFO[79] = 0
                                this._GenINFO[80] = 0
                                this._GenINFO[81] = 0
                                this._GenINFO[82] = 0
                                runLater(200, this.actor):
                                    this._GenINFO[79] = 0.1
                                this._GenINFO[83] = []
                                this._GenINFO[84] = []
                                this._GenINFO[86] = []
                                this._GenINFO[87] = []
                                this._GenINFO[91] = []
                                for r in range(18):
                                    this._GenINFO[83].push(0)
                                    this._GenINFO[84].push(0)
                                    this._GenINFO[86].push(0)
                                this._GenINFO[87].push("")
                                this._GenINFO[87].push(0)
                                this._GenINFO[87].push("")
                                this._GenINFO[87].push(0)
                                this._GenINFO[87].push("")
                                this._GenINFO[87].push(0)
                                this._GenINFO[91].push(0)
                                this._GenINFO[91].push(0)
                                this._GenINFO[91].push(0)
                                this._GenINFO[91].push(0)
                                this._GenINFO[91].push(0)
                                this._GenINFO[91].push(0)
                                this._GenINFO[91].push(0)
                                this._GenINFO[91].push(0)
                                this._GenINFO[91].push(0)
                                this._GenINFO[89] = Holes("MaxRerolls", 0, 0)
                                this._GenINFO[90] = Holes("MaxRevisions", 0, 0)
                                for r in range(len(this._UIinventory15[50])):
                                    if this._UIinventory15On[50][r] == 1:
                                        removeImage(this._UIinventory15[50][r])
                                this._UIinventory15[50] = []
                                this._UIinventory15On[50] = []
                                if len(this._UIinventory15[50]) < 2:
                                    for r in range(58):
                                        this._UIinventory15On[50].push(0)
                                    this._UIinventory15[50].push(addImgInst("HoleBraveryBG.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraverySq.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraverySq.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraverySq.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraverySq.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraverySq.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraverySq.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraverySq.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraverySq.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraverySq.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraveryRec.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraveryChoice0.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraveryChoice1.png"))
                                    for r in range(9):
                                        if Holes("Bravery_SwordsOwned", 0, 0) == round(r + 1)
                                            and Holes("B_UPG", 25, 1) == 1:
                                            this._UIinventory15[50].push(addImgInst("HoleBraverySwordb.png"))
                                        else:
                                            this._UIinventory15[50].push(addImgInst("HoleBraverySword.png"))
                                        GrowImgInstREAL(this._UIinventory15[50][round(13
                                          + r)], 1, 1, 1, "OriginCentered")
                                    this._UIinventory15[50].push(addImgInst("HoleBraveryHP.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraveryHPbar.png"))
                                    for r in range(30):
                                        this._UIinventory15[50].push(addImgInst("Blank.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraveryV.png"))
                                    this._UIinventory15[50].push(addImgInst("HoleBraveryChest.png"))
                                    GrowImgInstREAL(this._UIinventory15[50][55], 1, 1, 1, "OriginCentered")
                                    this._UIinventory15[50].push(addImgInst("HoleBraveryChest.png"))
                                    GrowImgInstREAL(this._UIinventory15[50][56], 1, 1, 1, "OriginCentered")
                                    this._UIinventory15[50].push(addImgInst("HoleBraveryChest.png"))
                                    GrowImgInstREAL(this._UIinventory15[50][57], 1, 1, 1, "OriginCentered")
                                attachImageToActor(
                                    this._UIinventory15[50][0],
                                    save.OriginPixelActor[7], 7, 7, 1
                                )
                                attachImageToActor(
                                    this._UIinventory15[50][10],
                                    save.OriginPixelActor[7], 233, 22, 1
                                )
                                this._UIinventory15On[50][0] = 1
                                this._UIinventory15[50][0].set_alpha(0)
                                fadeImageTo(this._UIinventory15[50][0], 1, 0.5, Easing.linear)
                                this._UIinventory15On[50][10] = 1
                                this._UIinventory15[50][10].set_alpha(0)
                                fadeImageTo(this._UIinventory15[50][10], 1, 0.5, Easing.linear)
                                this._TRIGGEREDtext = "a"
                                this._customEvent_CavernStuffz()
                                save.MenuType2 = 0
                                this._TRIGGEREDtext = "e1"
                                this._customEvent_CavernStuffz()
                            elif this._DRI == 1:
                                this._GenINFO[55] = 1
                                this._GenINFO[137] = Holes("MonumentRewardMulti", this._DRI, 0)
                                save.Holes[11][round(11 + this._DRI)] = 0
                                this._GenINFO[143] = new StringMap()
                                this._GenINFO[131] = 0
                                this._GenINFO[132] = Holes("J_StartHealth", 0, 0)
                                this._GenINFO[133] = Holes("J_StartCoins", 0, 0)
                                this._GenINFO[134] = Holes("J_Happiness", 0, 0)
                                this._GenINFO[135] = Holes("J_Dismissals", 0, 0)
                                this._GenINFO[136] = []
                                this._GenINFO[136].push(0)
                                this._GenINFO[136].push(0)
                                this._GenINFO[136].push(0)
                                this._GenINFO[136].push(0)
                                this._GenINFO[136].push(0)
                                this._GenINFO[136].push(0)
                                this._GenINFO[136].push(0)
                                this._GenINFO[136].push(0)
                                this._GenINFO[136].push(0)
                                this._GenINFO[136].push(0)
                                this._GenINFO[136].push(0)
                                this._GenINFO[138] = []
                                this._GenINFO[138].push(0)
                                this._GenINFO[138].push(0)
                                this._GenINFO[138].push(0)
                                this._GenINFO[138].push(0)
                                this._GenINFO[138].push(0)
                                this._GenINFO[138].push(0)
                                this._GenINFO[138].push(0)
                                this._GenINFO[138].push(0)
                                this._GenINFO[138].push(0)
                                this._GenINFO[139] = 0
                                runLater(20, this.actor):
                                    this._GenINFO[139] = 0.05
                                this._GenINFO[140] = 0
                                for r in range(len(this._UIinventory15[51])):
                                    if this._UIinventory15On[51][r] == 1:
                                        removeImage(this._UIinventory15[51][r])
                                this._UIinventory15[51] = []
                                this._UIinventory15On[51] = []
                                for r in range(45):
                                    this._UIinventory15On[51].push(0)
                                this._UIinventory15[51].push(addImgInst("HoleJusticeBG.png"))
                                this._UIinventory15[51].push(addImgInst("HoleJusticeRec.png"))
                                this._UIinventory15[51].push(addImgInst("HoleJusticeGavel.png"))
                                this._UIinventory15[51].push(addImgInst("HoleJusticeChoice0.png"))
                                this._UIinventory15[51].push(addImgInst("HoleJusticeChoice1.png"))
                                this._UIinventory15[51].push(addImgInst("HoleJusticeChoice2.png"))
                                this._UIinventory15[51].push(addImgInst("HoleJusticePpl0.png"))
                                this._UIinventory15[51].push(addImgInst("HoleBraverySq.png"))
                                this._UIinventory15[51].push(addImgInst("HoleBraverySq.png"))
                                this._UIinventory15[51].push(addImgInst("HoleBraverySq.png"))
                                this._UIinventory15[51].push(addImgInst("HoleBraveryChest.png"))
                                this._UIinventory15[51].push(addImgInst("HoleBraveryChest.png"))
                                this._UIinventory15[51].push(addImgInst("HoleBraveryChest.png"))
                                this._UIinventory15[51].push(addImgInst("HoleBraveryRec.png"))
                                for r in range(30):
                                    this._UIinventory15[51].push(addImgInst("Blank.png"))
                                this._UIinventory15[51].push(addImgInst("HoleJusticeV.png"))
                                for r in range(len(this._UIinventory15[52])):
                                    if this._UIinventory15On[52][r] == 1:
                                        removeImage(this._UIinventory15[52][r])
                                this._UIinventory15[52] = []
                                this._UIinventory15On[52] = []
                                attachImageToActor(
                                    this._UIinventory15[51][0],
                                    save.OriginPixelActor[7], 7, 7, 1
                                )
                                this._UIinventory15On[51][0] = 1
                                attachImageToActor(
                                    this._UIinventory15[51][1],
                                    save.OriginPixelActor[7], 16, 22, 1
                                )
                                this._UIinventory15On[51][1] = 1
                                this._TRIGGEREDtext = "a"
                                this._customEvent_CavernStuffz()
                                save.MenuType2 = 0
                                this._TRIGGEREDtext = "f1"
                                this._customEvent_CavernStuffz2()
                            elif this._DRI == 2:
                                if IsXYmouseWithinBounds(0, 60, 0, 60) == 1:
                                    this._GenINFO[210] = 1
                                else:
                                    this._GenINFO[210] = 0
                                this._GenINFO[55] = 1
                                this._GenINFO[193] = 0
                                this._GenINFO[194] = Holes("W_attempts", 0, 0)
                                this._GenINFO[195] = Holes("W_timePerMatch", 0, 0)
                                this._GenINFO[196] = 0
                                this._GenINFO[197] = []
                                for r in range(44):
                                    this._GenINFO[197].push(0)
                                this._GenINFO[198] = []
                                for r in range(44):
                                    this._GenINFO[198].push(-1)
                                this._GenINFO[199] = -1
                                this._GenINFO[200] = Holes("W_instamatches", 0, 0)
                                this._GenINFO[201] = Holes("MonumentRewardMulti", this._DRI, 0)
                                if this._GenINFO[210] == 0:
                                    save.Holes[11][round(11 + this._DRI)] = 0
                                this._GenINFO[202] = []
                                this._GenINFO[203] = -1
                                this._GenINFO[204] = 0
                                for r in range(44):
                                    this._GenINFO[198].push(0)
                                this._GenINFO[207] = []
                                this._GenINFO[207].push(0)
                                this._GenINFO[207].push(0)
                                this._GenINFO[207].push(0)
                                this._GenINFO[207].push(0)
                                this._GenINFO[207].push(0)
                                this._GenINFO[207].push(0)
                                this._GenINFO[207].push(0)
                                this._GenINFO[207].push(0)
                                this._GenINFO[207].push(0)
                                this._GenINFO[208] = []
                                this._GenINFO[208].push(0)
                                this._GenINFO[208].push(0)
                                this._GenINFO[208].push(0)
                                this._GenINFO[208].push(0)
                                this._GenINFO[208].push(0)
                                this._GenINFO[208].push(0)
                                this._GenINFO[208].push(0)
                                this._GenINFO[208].push(0)
                                this._GenINFO[208].push(0)
                                this._GenINFO[208].push(0)
                                this._GenINFO[208].push(0)
                                this._GenINFO[209] = 0
                                for r in range(len(this._UIinventory15[67])):
                                    if this._UIinventory15On[67][r] == 1:
                                        removeImage(this._UIinventory15[67][r])
                                this._UIinventory15[67] = []
                                this._UIinventory15On[67] = []
                                for r in range(106):
                                    this._UIinventory15On[67].push(0)
                                for r in range(44):
                                    this._UIinventory15[67].push(addImgInst("HoleWisdomCard.png"))
                                for r in range(44):
                                    this._UIinventory15[67].push(addImgInst("Blank.png"))
                                this._UIinventory15[67].push(addImgInst("HoleWisdomBG.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraveryRec.png"))
                                this._UIinventory15[67].push(addImgInst("BlackBarZ.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraverySq.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraverySq.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraverySq.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraveryChest.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraveryChest.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraveryChest.png"))
                                this._UIinventory15[67].push(addImgInst("HoleWisdomV.png"))
                                this._UIinventory15[67].push(addImgInst("HoleWisdomBar.png"))
                                this._UIinventory15[67].push(addImgInst("HoleWisdomSel.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraverySq.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraverySq.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraverySq.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraveryChest.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraveryChest.png"))
                                this._UIinventory15[67].push(addImgInst("HoleBraveryChest.png"))
                                attachImageToActor(
                                    this._UIinventory15[67][88],
                                    save.OriginPixelActor[7], 7, 7, 1
                                )
                                this._UIinventory15On[67][88] = 1
                                attachImageToActor(
                                    this._UIinventory15[67][98],
                                    save.OriginPixelActor[7], 251, 22, 1
                                )
                                this._UIinventory15On[67][98] = 1
                                attachImageToActor(
                                    this._UIinventory15[67][90],
                                    save.OriginPixelActor[7], 707, 34, 1
                                )
                                this._UIinventory15[67][90].set_alpha(0)
                                fadeImageTo(this._UIinventory15[67][90], 1, 0.7, Easing.quadOut)
                                this._UIinventory15On[67][90] = 1
                                attachImageToActor(
                                    this._UIinventory15[67][99],
                                    save.OriginPixelActor[7], 0, 0, 1
                                )
                                this._UIinventory15[67][99].set_alpha(0)
                                this._UIinventory15On[67][99] = 1
                                AdjustImgInst("width", this._UIinventory15[67][90], 0)
                                this._TRIGGEREDtext = "a"
                                this._customEvent_CavernStuffz()
                                save.MenuType2 = 0
                                this._TRIGGEREDtext = "f2"
                                this._customEvent_CavernStuffz3()
                        elif "" == this._GenINFO[74]:
                            this._GenINFO[75] = "No_more_stories_for_at_least_"
                            this._DN1 = 72000 * (1
                              - Holes("MonumentRewardMulti", this._DRI, 0))
                            this._GenINFO[75] = if this._DN1 > 3600 then this._GenINFO[75]
                              + (ceil(this._DN1 / 3600) + "_hours") else this._GenINFO[75]
                              + (ceil(this._DN1 / 60) + "_minutes")
                            s = 0
                            while s < len(str(this._GenINFO[75])):
                                r = [s++]
                                runLater(30 * r[0], this.actor) with t = r:
                                    if len(str(this._GenINFO[74])) == t[0]:
                                        this._GenINFO[74] = str(this._GenINFO[74])
                                          + str(this._GenINFO[75]).charAt(t[0])
                    if IsXYmouseWithinBounds(23, 334, 79, 314) == 1:
                        this._DN1 = floor((getMouseY() - 79) / 30)
                        if this._DN1 == save.Holes[14][round(1 + 2 * this._DRI)]
                            and save.Holes[14][round(2 * this._DRI)] >= CustomLists.HolesInfo[30][floor(this._DN1)]:
                            save.Holes[14][round(1 + 2 * this._DRI)] += 1
                            for index2 in range(8):
                                fadeImageTo(this._UIinventory15[43][round(index2
                                  + 8 * this._DN1)], 0, 1.2, Easing.expoIn)
                                spinImageBy(this._UIinventory15[43][round(index2
                                  + 8 * this._DN1)], randomInt(100, 350)
                                  * pow(-1, randomInt(1, 2)), 1.2, Easing.quadOut)
                                moveImageBy(this._UIinventory15[43][round(index2
                                  + 8 * this._DN1)], randomInt(-30, 30), randomInt(-30, 30), 1.5, Easing.quadOut)
                                GrowImgInstREAL(this._UIinventory15[43][round(index2
                                  + 8 * this._DN1)], 0, 0, 1, "Normal In")
        elif save.MenuType2 == 0:
            this._DN1 = max(
                0,
                save.Holes[0][save.GetPlayersUsernames.indexOf(UserInfo_entry)]
            )
            if save.OptionsList[18] == 0
                and save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[47] == 0
                and MiningChance() == 0
                and MovementBlocker() == 1
                and IsXYmouseWithinBounds(CustomLists.HolesInfo[23][floor(4 * this._DN1)], CustomLists.HolesInfo[23][floor(4 * this._DN1 + 1)], CustomLists.HolesInfo[23][floor(4 * this._DN1 + 2)], CustomLists.HolesInfo[23][floor(4 * this._DN1 + 3)]) == 1
                and (this._DN1 != 10 or save.BlockMovement == 0):
                if this._DN1 == 3
                    and save.Holes[14][0] < 1
                    or this._DN1 == 9
                    and save.Holes[14][2] < 1:
                    this._GenINFO[75] = if this._DN1 == 3 then "I_speak_not_to_those_who_show_no_respect..._swap_to_a_different_character,_and_return_to_this_one_after_1_hour." else "Show_some_respect_if_you_wish_to_stand_before_me..._swap_to_a_different_character,_and_return_to_this_one_after_1_hour."
                    s = 0
                    while s < len(str(this._GenINFO[75])):
                        r = [s++]
                        runLater(30 * r[0], this.actor) with t = r:
                            if len(str(this._GenINFO[74])) == t[0]:
                                this._GenINFO[74] = str(this._GenINFO[74])
                                  + str(this._GenINFO[75]).charAt(t[0])
                elif this._GenINFO[55] == 0 and this._GenINFO[98] == 0:
                    runLater(20, this.actor):
                        this._TRIGGEREDtext = "ab"
                        this._customEvent_CavernStuffz()
```

**Uses:** `AdjustImgInst`, `DialogueETC`, `GrowImgInstREAL`, `Holes`, `IsXYmouseWithinBounds`, `MiningChance`, `MovementBlocker`, `Player`, `_customEvent_CavernStuffz`, `_customEvent_CavernStuffz2`, `_customEvent_CavernStuffz3`, `_customEvent_HoleStuffz`, `addImgInst`, `charAt`, `getY`, `indexOf`, `push`, `setAnimation`, `setXVelocity`, `set_alpha`, `set_rotation`  
**Reads:** `AFKtarget`, `AttackSelected`, `BlockMovement`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyNumber`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `Holes`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsList`, `OptionsListAccount`, `OriginPixelActor`, `OtherPlayers`, `PixelHelperActor`, `PlayerHP`, `UserInfo`  

### _event_caverns617

**Tables:** `HoleFountUPG[*][*]`, `HoleFountUPG[*][*][2]`, `HolesInfo[48][*]`, `HolesInfo[71][*]`

```python
if this.wrapper.enabled and save.CurrentMap == 216:
    i = save.OtherPlayers
    if i[str(save.UserInfo[0])].getY() > 500
        and this._GenINFO[55] == 0
        and save.OptionsList[18] == 0
        and (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
        and (save.MenuType2 == 0 or save.MenuType2 == 69):
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 17
            and save.MenuType2 == 69:
            if IsXYmouseWithinBounds(916, 941, 17, 42) == 1
                or IsXYmouseWithinBounds(0, 960, 0, 260) == 0:
                this._TRIGGEREDtext = "a"
                this._customEvent_CavernStuffz()
                save.MenuType2 = 0
            elif IsXYmouseWithinBounds(700, 915, 17, 42) == 1:
                this._GenINFO[270] = if this._GenINFO[270] == 0 then 1 else 0
            elif IsXYmouseWithinBounds(25, 925, 210, 250) == 1:
                this._DN1 = floor((getMouseX() - 22) / 152)
                if save.OptionsListAccount[639] >= 1 and this._GenINFO[270] == 0:
                    if save.OptionsListAccount[round(654 + (floor(this._DN1 / 2) + 6 * this._GenINFO[270]))] >= 0.1:
                        save.OptionsListAccount[666] = round(this._DN1 + 1)
                elif save.OptionsListAccount[646] >= 1 and this._GenINFO[270] == 1:
                    save.OptionsListAccount[667] = round(this._DN1 + 1)
            else:
                for index in range(12):
                    this._DRI = index
                    if IsXYmouseWithinBounds(round(round(21 + 152 * floor(index / 2))), round(round(169 + 152 * floor(index / 2))), round(41 + 84 * round(index - 2 * floor(index / 2))), round(122 + 84 * round(index - 2 * floor(index / 2)))) == 1:
                        this._DN1 = save.OptionsListAccount[round(654
                          + (floor(this._DRI / 2) + 6 * this._GenINFO[270]))]
                        this._DN2 = Holes("Cglunko_upgCost", round(this._DRI
                          + 12 * this._GenINFO[270]), 0)
                        if this._DN1 >= this._DN2:
                            if round(index + 12 * this._GenINFO[270]) == 5:
                                for index2 in range(28):
                                    if save.Ribbon[index2] == 0:
                                        save.Ribbon[index2] = 15
                                        save.OptionsListAccount[round(654
                                          + (floor(this._DRI / 2)
                                          + 6 * this._GenINFO[270]))] = this._DN1
                                          - this._DN2
                                        save.OptionsListAccount[round(630
                                          + round(this._DRI
                                          + 12 * this._GenINFO[270]))] = round(save.OptionsListAccount[round(630
                                          + round(this._DRI + 12 * this._GenINFO[270]))]
                                          + 1)
                                        if save.OptionsListAccount[round(654 + (floor(this._DRI / 2) + 6 * this._GenINFO[270]))] <= 0:
                                            save.OptionsListAccount[round(654
                                              + (floor(this._DRI / 2)
                                              + 6 * this._GenINFO[270]))] = 0.1
                                        break
                            else:
                                save.OptionsListAccount[round(654
                                  + (floor(this._DRI / 2)
                                  + 6 * this._GenINFO[270]))] = this._DN1
                                  - this._DN2
                                save.OptionsListAccount[round(630
                                  + round(this._DRI + 12
                                  * this._GenINFO[270]))] = round(save.OptionsListAccount[round(630
                                  + round(this._DRI + 12 * this._GenINFO[270]))]
                                  + 1)
                                if save.OptionsListAccount[round(654 + (floor(this._DRI / 2) + 6 * this._GenINFO[270]))] <= 0:
                                    save.OptionsListAccount[round(654
                                      + (floor(this._DRI / 2)
                                      + 6 * this._GenINFO[270]))] = 0.1
                                save.OptionsListAccount[604] = round(save.OptionsListAccount[604]
                                  + 1)
                                if round(index + 12 * this._GenINFO[270]) == 0:
                                    save.Holes[7][floor(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])])] = round(save.Holes[7][floor(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])])]
                                      + 1)
                                    this._DN1 = Holes("createOpal", 480, 330)
                                if round(index + 12 * this._GenINFO[270]) == 2:
                                    performETCaction("MonsterRespawnTimeReset")
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 14
            and save.MenuType2 == 69:
            if IsXYmouseWithinBounds(275, 706, 0, 226) == 0:
                this._TRIGGEREDtext = "a"
                this._customEvent_CavernStuffz()
                save.MenuType2 = 0
            else:
                for index3 in range(3):
                    if not (IsXYmouseWithinBounds(302 + 124 * index3, 422 + 124 * index3, 71, 154) != 1
                        or Holes("CanWeAffordTemple", index3, 0) != 1
                        or index3 == 1
                        and this._GenINFO[118] == 1):
                        save.Holes[11][56] = max(0.05, save.Holes[11][56]
                          - Holes("TempleTorchCost", index3, 0))
                        save.Holes[11][round(57 + index3)] += 1
                        if index3 == 1
                            and randomFloat() < Holes("TempleTorchBonuses", 1, 0):
                            this._GenINFO[118] = 1
                            save.Holes[11][57] = 0
                            this._TRIGGEREDtext = "a"
                            this._customEvent_CavernStuffz()
                            save.MenuType2 = 0
                            save.DummyText3 = "CenturionGolem"
                            CreateMonster("caveC", 1, randomInt(99, 861))
                            AddStatusToMonster(
                                "StatusBuffDmg",
                                getLastCreatedActor(), 99999
                            )
                            AddStatusToMonster(
                                "StatusSkull"
                                + round(min(16, 6 + save.Holes[11][26])),
                                getLastCreatedActor(), 99999
                            )
                            startShakingScreen(0.004, 0.6)
                        if index3 == 2:
                            performETCaction("MonsterRespawnTimeReset")
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 13
            and save.MenuType2 == 69:
            this._DN4 = -1
            this._DN2 = -1
            if IsXYmouseWithinBounds(400, 510, 150, 322) == 1:
                this._DN2 = 0
            this._DT1 = "62,194,460,564,670"
            this._DT2 = "-50,-76,-100,-40,-22"
            for index4 in range(5):
                if Holes("GambitChallengeUnlocked", round(index4 + 1), 0) == 1
                    and IsXYmouseWithinBounds(round(89 + this._DT1.split(",")[index4]), 80 + round(100 + this._DT1.split(",")[index4]), round(800 - getScreenY() + this._DT2.split(",")[index4]), 160 + round(800 - getScreenY() + this._DT2.split(",")[index4])) == 1:
                    this._DN2 = round(index4 + 1)
            if this._GenINFO[188] != -1
                and IsXYmouseWithinBounds(395, 550, 60, 106) == 1
                and save.Holes[11][64] == 0:
                this._GenINFO[189] = 0
                if not (randomFloat() < 0.5
                    and Holes("StudyBolaiaBonuses", 13, 99) == 1):
                    save.Holes[11][64] = 1
                save.PixelHelperActor[24].ActorEvents_623._GenINFO[146] = 10
                save.PixelHelperActor[24].ActorEvents_623._GenINFO[114] = -1
                save.Summon[3][0] = min(3, round(save.Summon[3][0]))
                save.MenuType2 = 59
                save.PixelHelperActor[24].ActorEvents_623._TRIGGEREDtext = "j"
                save.PixelHelperActor[24].shout("_customEvent_SummonStuff")
                if this._GenINFO[188] == 1:
                    save.PixelHelperActor[24].ActorEvents_623._GenINFO[123] = 1
                    save.PixelHelperActor[24].ActorEvents_623._GenINFO[124] = 1
            if IsXYmouseWithinBounds(515, 615, 0, 40) == 1:
                this._GenINFO[192] = if this._GenINFO[192] == 0 then 1 else 0
            elif IsXYmouseWithinBounds(25, 322, 55, 192) == 1:
                this._DN4 = round(max(0, min(7, floor((getMouseY() - 55) / 17))))
            elif IsXYmouseWithinBounds(628, 925, 4, 192) == 1:
                this._DN4 = round(8 + max(0, min(10, floor((getMouseY() - 4) / 17))))
            if this._DN4 >= 0:
                if "梦" in str(str(CustomLists.HolesInfo[71 = GambitBonuses][floor(this._DN4)]).split("|")[3])
                    and Holes("GambitPts", 777, 0) >= Holes("GambitPtsREQ", this._GenINFO[191], 0):
                    this._GenINFO[191] = if this._DN4 == this._GenINFO[191] then -1 else this._DN4
            elif getMouseY() > 205
                or IsXYmouseWithinBounds(239, 431, 132, 207) == 1
                or IsXYmouseWithinBounds(516, 618, 132, 207) == 1
                or this._DN2 == 0:
                if this._DN2 == -1:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz()
                    save.MenuType2 = 0
                else:
                    this._GenINFO[188] = this._DN2
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 10:
            if save.MenuType2 == 69:
                if getMouseY() > 223
                    or IsXYmouseWithinBounds(0, 340, 120, 225) == 1
                    and Holes("JarExtraUI", 1, 0) == 0
                    or IsXYmouseWithinBounds(0, 614, 0, 306) == 0
                    and Holes("JarExtraUI", 2, 0) == 0:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz()
                    save.MenuType2 = 0
                elif IsXYmouseWithinBounds(297, 328, 67, 99) == 1
                    and Holes("CanWeAfford_Jar", 0, 0) == 1:
                    save.Holes[9][round(20 + save.Holes[11][37 = Jar types owned])] -= Holes("JarNewJar_Cost", 0, 0)
                    save.Holes[11][37 = Jar types owned] = round(save.Holes[11][37 = Jar types owned]
                      + 1)
                for r in range(3):
                    if Holes("JarProductionSlots", 0, 0) > r:
                        if save.Holes[25][r] != 0
                            and IsXYmouseWithinBounds(370, 406, 23 + 57 * r, 56 + 57 * r) == 1:
                            save.Holes[25][r] = max(0, round(save.Holes[25][r] - 1))
                        elif save.Holes[25][r] != Holes("JarTypesOwned", 0, 0)
                            and IsXYmouseWithinBounds(552, 589, 23 + 57 * r, 56 + 57 * r) == 1:
                            save.Holes[25][r] = max(0, round(save.Holes[25][r] + 1))
                if IsXYmouseWithinBounds(512, 610, 0, 21) == 1:
                    this._GenINFO[180] = if this._GenINFO[180] == 1 then 0 else 1
                if Holes("CanWeBreakAll", 0, 0) == 1
                    and IsXYmouseWithinBounds(350, 437, 0, 21) == 1:
                    this._GenINFO[187] = len(save.Jars)
                    i = 0
                    while i < floor(this._GenINFO[187]):
                        r = [i++]
                        runLater(70 * r[0], this.actor) with t = r:
                            this._GenINFO[186] = this._GenINFO[187] - (t[0] + 1)
                            this._TRIGGEREDtext = "j"
                            this._customEvent_CavernStuffz2()
                            this._GenINFO[186] = -1
                this._DN1 = -1
                i = 0
                while i < 40:
                    r = i
                    i += 1
                    if r < 16:
                        if save.Holes[24][r] >= 1:
                            this._DN2 = round(18 + 41 * (r - 8 * floor(r / 8)))
                            this._DN3 = round(110 + 41 * floor(r / 8))
                            if IsXYmouseWithinBounds(this._DN2, this._DN2 + 41, this._DN3, this._DN3 + 41) == 1:
                                this._DN1 = r
                    elif Holes("JarExtraUI", 2, 0) == 1 and save.Holes[24][r] >= 1:
                        this._DN2 = round(616 + 41 * (r - 8 * floor(r / 8)))
                        this._DN3 = round(66 + 41 * floor((r - 16) / 8))
                        if IsXYmouseWithinBounds(this._DN2, this._DN2 + 41, this._DN3, this._DN3 + 41) == 1:
                            this._DN1 = r
                if this._DN1 == this._GenINFO[179]:
                    this._GenINFO[179] = -1
                    if Holes("StudyBolaiaBonuses", 10, 99) == 1:
                        if this._DN1 == save.Holes[11][62]:
                            save.Holes[11][62] = -1
                        elif this._DN1 != -1:
                            save.Holes[11][62] = this._DN1
                else:
                    this._GenINFO[179] = this._DN1
            else:
                this._TRIGGEREDtext = "j"
                this._customEvent_CavernStuffz2()
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 15:
            if save.MenuType2 == 69:
                if IsXYmouseWithinBounds(0, 960, 286, 540) != 1
                    or IsXYmouseWithinBounds(776, 960, 298, 389) == 1
                    and Holes2("Fountain_BonTOT", 1, 10) >= 1:
                    for r in range(20):
                        this._DL1 = CustomLists.HoleFountUPG[floor(save.Holes[11][80])][r]
                        this._DN1 = round(str(this._DL1[2]).split(",")[0])
                        this._DN2 = round(str(this._DL1[2]).split(",")[1])
                        if IsXYmouseWithinBounds(this._DN1 + -5, this._DN1 + 53, this._DN2 + -5, this._DN2 + 53) == 1
                            and Holes2("Fountain_UpgUnlocked", save.Holes[11][80], r) == 1:
                            if this._GenINFO[267] == r:
                                this._GenINFO[267] = -1
                                this._UIinventory15[42][5].set_alpha(0)
                            else:
                                this._GenINFO[267] = r
                                this._UIinventory15[42][5].set_alpha(1)
                                setXForImage(this._UIinventory15[42][5], round(str(this._DL1[2]).split(",")[0]
                                  + -16))
                                setYForImage(this._UIinventory15[42][5], round(str(this._DL1[2]).split(",")[1]
                                  + -16))
                    for r in range(10): # walks save.Number2Letter[0..9]
                        if IsXYmouseWithinBounds(217 + 55 * r, 272 + 55 * r, 0, 46) == 1:
                            if this._GenINFO[269] == 1:
                                if Holes2("Fountain_BonTOT", 1, 11) >= 1
                                    and save.Holes[9][round(30 + r)] > 0:
                                    save.Holes[11][82] = r
                            elif Holes2("Fountain_BonTOT", 1, 12) >= 1
                                and save.Holes[9][round(30 + r)] > 0:
                                if str(save.Number2Letter[r]) not in str(save.Holes[11][83]):
                                    save.Holes[11][83] += str(save.Number2Letter[r])
                                else:
                                    save.Holes[11][83] = StringTools.replace(str(save.Holes[11][83]), str(save.Number2Letter[r]), "")
                    this._GenINFO[269] = 0
                    if IsXYmouseWithinBounds(868, 960, 214, 260) == 1
                        and this._GenINFO[267] >= 0:
                        this._TRIGGEREDtext = "Y"
                        this._customEvent_CavernStuffz3()
                        if save.Holes[11][80] == 0
                            and this._GenINFO[267] == 10
                            and save.CurrentMap == 216:
                            this._TRIGGEREDtext = "d"
                            this._customEvent_CavernStuffz3()
                    if IsXYmouseWithinBounds(867, 960, 326, 367) == 1
                        and this._GenINFO[267] >= 0
                        and Holes("CanWeBUY_Marbleize", save.Holes[11][80], this._GenINFO[267]) == 1
                        and Holes("CanWeAfford_Marbleize", save.Holes[11][80], this._GenINFO[267]) == 1:
                        save.Holes[11][81] -= Holes("Fount_MarbleizeCost", save.Holes[11][80], this._GenINFO[267])
                        save.Holes[32][floor(save.Holes[11][80])][floor(this._GenINFO[267])] = round(save.Holes[32][floor(save.Holes[11][80])][floor(this._GenINFO[267])]
                          + 1)
                        this._DRI = Holes2("Fountain_BonTOT", -1, 0)
                    if IsXYmouseWithinBounds(89, 125, 61, 97) == 1
                        and Holes("CanWeAfford_Fountain", 0, 0) == 1:
                        save.Holes[9][round(30
                          + min(9, floor(save.Holes[7][15]
                          / 5)))] -= Holes("Fountain_OpalCost", 0, 0)
                        save.Holes[7][15] = round(save.Holes[7][15] + 1)
                        this._DN1 = Holes("createOpal", 480, 305)
                    if IsXYmouseWithinBounds(127, 212, 56, 99) == 1:
                        if save.Holes[11][80] == Holes2("Fountain_WatersOwned", 0, 0):
                            save.Holes[11][80] = 0
                        else:
                            save.Holes[11][80] = round(save.Holes[11][80] + 1)
                        this._UIinventory15[42][5].set_alpha(0)
                        this._GenINFO[267] = -1
                        this._TRIGGEREDtext = "Z"
                        this._customEvent_CavernStuffz3()
                    if IsXYmouseWithinBounds(120, 212, 0, 34) == 1:
                        for index5 in range(floor(Holes2("SpacesOwned", 0, 0))):
                            this._DRI = index5
                            this._TRIGGEREDtext = "e" + this._DRI
                            this._customEvent_CavernStuffz3()
                else:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz()
                    save.MenuType2 = 0
            else:
                for index6 in range(floor(Holes2("SpacesOwned", 0, 0))):
                    this._DRI = index6
                    if len(save.Holes[29][index6]) >= 1
                        and IsXYmouseWithinBounds(Holes2("Fount_SpaceXY", index6, 0) - 19, Holes2("Fount_SpaceXY", index6, 0) - 19 + 40, Holes2("Fount_SpaceXY", index6, 1) - Holes2("Fount_SpaceXY", 0, 2) - (7 * len(save.Holes[29][index6]) + 25), Holes2("Fount_SpaceXY", index6, 1) + 15 - Holes2("Fount_SpaceXY", 0, 2)) == 1:
                        this._TRIGGEREDtext = "e" + this._DRI
                        this._customEvent_CavernStuffz3()
                        break
        if save.MenuType2 == 69:
            if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 8:
                if IsXYmouseWithinBounds(310, 660, 25, 195) == 0:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz()
                    save.MenuType2 = 0
                if IsXYmouseWithinBounds(350, 600, 100, 180) == 1
                    and Holes("CanFightMatriarch", 0, 0) == 1
                    and this._GenINFO[118] == 0:
                    this._GenINFO[118] = 1
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz()
                    save.MenuType2 = 0
                    save.DummyText3 = "MonarchMush"
                    CreateMonster("caveB", 1, randomInt(99, 861))
                    AddStatusToMonster(
                        "StatusBuffDmg",
                        getLastCreatedActor(), 99999
                    )
                    AddStatusToMonster(
                        "StatusSkull"
                        + round(min(16, 6 + save.Holes[11][26])),
                        getLastCreatedActor(), 99999
                    )
                    startShakingScreen(0.004, 0.6)
            if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 6:
                if (IsXYmouseWithinBounds(351, 658, 216, 295) == 1 or getMouseY() > 290)
                    and this._UIinventory15[44][0].get_alpha() >= 1:
                    this._TRIGGEREDtext = "a"
                    this._customEvent_CavernStuffz()
                    save.MenuType2 = 0
                if IsXYmouseWithinBounds(212, 330, 146, 205) == 1
                    and this._GenINFO[115] >= 0
                    and save.Holes[11][25] >= Holes("LampWishCost", this._GenINFO[115], 0):
                    save.Holes[11][25] -= Holes("LampWishCost", this._GenINFO[115], 0)
                    save.Holes[21][floor(this._GenINFO[115])] = round(save.Holes[21][floor(this._GenINFO[115])]
                      + 1)
                    this._UIinventory15[44][1].set_rotation(30)
                    spinImageTo(this._UIinventory15[44][1], 0, 1.3, Easing.elasticOut)
                    if this._GenINFO[115] == 0:
                        save.Holes[11][24] = min(12, save.Holes[11][24] + 1)
                    elif this._GenINFO[115] == 1:
                        if this._GenINFO[124] == 0:
                            save.Holes[3][0] = 0
                            save.Holes[3][1] = 0
                            save.Holes[3][2] = 0
                            save.Holes[3][3] = 0
                            save.Holes[3][4] = 0
                            save.Holes[3][5] = 0
                            save.Holes[3][6] = 0
                            save.Holes[3][7] = 0
                            this._TRIGGEREDtext = "d"
                            this._customEvent_CavernStuffz()
                        elif this._GenINFO[124] == 1:
                            this._DRI = 0
                            for r in range(len(save.Holes[round(this._DRI + 4)])):
                                save.Holes[round(this._DRI + 4)][r] = 0
                            this._DRI = 1
                            for r in range(len(save.Holes[round(this._DRI + 4)])):
                                save.Holes[round(this._DRI + 4)][r] = 0
                            this._DRI = 2
                            for r in range(len(save.Holes[round(this._DRI + 4)])):
                                save.Holes[round(this._DRI + 4)][r] = 0
                        elif this._GenINFO[124] == 2:
                            for index7 in range(len(save.Holes[24])):
                                save.Holes[24][index7] = min(1, save.Holes[24][index7])
                        else:
                            for index8 in range(len(save.Holes[28])):
                                save.Holes[28][index8] = -1
                    elif this._GenINFO[115] == 2:
                        save.Holes[7][6] = round(save.Holes[7][6] + 1)
                        this._DN1 = Holes("createOpal", 480, 265)
                    elif this._GenINFO[115] == 3:
                        save.Holes[14][round(2 * this._GenINFO[125])] += 12
                if IsXYmouseWithinBounds(12, 345, 70, 145) == 1:
                    if this._GenINFO[115] == 1:
                        if getMouseX() < 175:
                            this._GenINFO[124] = max(0, this._GenINFO[124] - 1)
                        else:
                            this._GenINFO[124] = min(3, this._GenINFO[124] + 1)
                    elif this._GenINFO[115] == 3:
                        if getMouseX() < 175:
                            this._GenINFO[125] = max(0, this._GenINFO[125] - 1)
                        else:
                            this._GenINFO[125] = min(2, this._GenINFO[125] + 1)
                if IsXYmouseWithinBounds(360, 960, 0, 260) == 1:
                    this._DN1 = -1
                    this._DN2 = 999
                    for index9 in range(12):
                        this._DN3 = DistanceEqn(
                            CustomLists.HolesInfo[48][2 * index9]
                            + 55, CustomLists.HolesInfo[48][2 * index9 + 1] - 10
                            + 55, getMouseX(), getMouseY()
                        )
                        if save.Holes[11][24] >= index9
                            and this._DN3 < 45
                            and save.Holes[11][24] >= index9
                            and this._DN3 < this._DN2:
                            this._DN2 = this._DN3
                            this._DN1 = index9
                    if this._DN1 == this._GenINFO[115]:
                        if this._DN1 >= 0:
                            GrowImgInstREAL(this._UIinventory15[45][floor(this._DN1)], 100, 100, 1, "Strong Out")
                        this._GenINFO[115] = -1
                    elif this._DN1 >= 0:
                        if this._GenINFO[115] >= 0:
                            GrowImgInstREAL(this._UIinventory15[45][floor(this._GenINFO[115])], 100, 100, 1, "Strong Out")
                        this._GenINFO[115] = this._DN1
                        GrowImgInstREAL(this._UIinventory15[45][floor(this._GenINFO[115])], 150, 150, 1, "Strong Out")
                    else:
                        if this._GenINFO[115] >= 0:
                            GrowImgInstREAL(this._UIinventory15[45][floor(this._GenINFO[115])], 100, 100, 1, "Strong Out")
                        this._GenINFO[115] = -1
```

**Uses:** `AddStatusToMonster`, `CreateMonster`, `DistanceEqn`, `GrowImgInstREAL`, `Holes`, `Holes2`, `IsXYmouseWithinBounds`, `_customEvent_CavernStuffz`, `_customEvent_CavernStuffz2`, `_customEvent_CavernStuffz3`, `getY`, `get_alpha`, `indexOf`, `performETCaction`, `set_alpha`, `set_rotation`, `shout`, `split`  
**Reads:** `AttackSelected`, `CurrentMap`, `CustomLists`, `DummyText3`, `GetPlayersUsernames`, `Holes`, `Jars`, `MenuType`, `MenuType2`, `Number2Letter`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `Ribbon`, `Summon`, `UserInfo`  

### _event_monumentgameplay

**Tables:** `HolesInfo[36][*]`, `HolesInfo[62][*]`

```python
HolesInfo_entry = str(CustomLists.HolesInfo[62][floor(this._GenINFO[141])])
if this.wrapper.enabled and save.CurrentMap == 216:
    i = save.OtherPlayers
    n = str(save.UserInfo[0])
    if i[n].getY() > 500:
        MenuType_value = save.MenuType == 0
            or save.MenuType == 6
            and save.AttackSelected == -1
        MenuType2_value = save.MenuType2 == 0
            or save.MenuType2 == 69
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 12
            and this._GenINFO[55] == 1
            and MenuType_value
            and MenuType2_value:
            if this._GenINFO[193] == 0 or this._GenINFO[193] == 1:
                if IsXYmouseWithinBounds(15, 944, 57, 443) == 1:
                    this._DN4 = max(
                        0,
                        min(
                            43,
                            round(
                                floor((getMouseX() - 15) / 85) + 11
                                * floor((getMouseY() - 57) / 98)
                            )
                        )
                    )
                    if this._GenINFO[198][floor(this._DN4)] == 0
                        and this._GenINFO[199] != this._DN4
                        and this._GenINFO[202][floor(this._DN4)] == 0:
                        if this._GenINFO[193] == 0:
                            this._GenINFO[193] = 1
                            this._GenINFO[199] = this._DN4
                            this._GenINFO[202][floor(this._DN4)] = 1000
                        elif this._GenINFO[193] == 1:
                            this._GenINFO[193] = 0
                            this._GenINFO[195] = Holes("W_timePerMatch", 0, 0)
                            this._GenINFO[203] = -1
                            this._GenINFO[204] = 1
                            if this._GenINFO[197][floor(this._GenINFO[199])] == this._GenINFO[197][floor(this._DN4)]:
                                this._GenINFO[198][floor(this._GenINFO[199])] = 1
                                this._GenINFO[198][floor(this._DN4)] = 1
                            else:
                                this._GenINFO[194] = round(this._GenINFO[194] - 1)
                            this._TRIGGEREDtext = "c" + this._DN4
                            this._customEvent_CavernStuffz3()
                            this._TRIGGEREDtext = "c" + this._GenINFO[199]
                            this._customEvent_CavernStuffz3()
                            this._GenINFO[199] = -1
                            if this._GenINFO[210] == 0:
                                if this._GenINFO[206] == 0
                                    and Holes("MonumentHRbonuses", 2, 2) == 1:
                                    for index in range(11):
                                        this._DRI = round(11
                                          * floor(this._DN4 / 11)
                                          + index)
                                        if this._GenINFO[198][floor(this._DRI)] == 0
                                            and this._GenINFO[202][floor(this._DRI)] == 0:
                                            this._TRIGGEREDtext = "c" + this._DRI
                                            this._customEvent_CavernStuffz3()
                                elif this._GenINFO[206] == 3
                                    and Holes("MonumentHRbonuses", 2, 5) == 1:
                                    for index2 in range(12):
                                        this._DRI = round(this._DN4
                                          - 11 * floor(this._DN4 / 11)
                                          - 1 + (index2 + 8 * floor(index2 / 3)))
                                        if this._DRI >= 0
                                            and this._DRI <= 43
                                            and this._GenINFO[198][floor(this._DRI)] == 0
                                            and this._GenINFO[202][floor(this._DRI)] == 0:
                                            this._TRIGGEREDtext = "c" + this._DRI
                                            this._customEvent_CavernStuffz3()
                                this._GenINFO[206] = round(this._GenINFO[206] + 1)
                elif IsXYmouseWithinBounds(893, 960, 0, 60) == 1
                    and this._GenINFO[200] >= 1
                    and this._GenINFO[193] == 0:
                    this._GenINFO[195] = Holes("W_timePerMatch", 0, 0)
                    this._GenINFO[200] = round(this._GenINFO[200] + -1)
                    this._DN1 = randomInt(0, 43)
                    while this._GenINFO[198][floor(this._DN1)] != 0:
                        this._DN1 = randomInt(0, 43)
                    this._DN2 = 0
                    for index3 in range(44):
                        if this._GenINFO[197][index3] == this._GenINFO[197][floor(this._DN1)]
                            and this._DN1 != index3:
                            this._DN2 = index3
                            break
                    this._GenINFO[198][floor(this._DN1)] = 1
                    this._GenINFO[198][floor(this._DN2)] = 1
                    this._GenINFO[202][floor(this._DN1)] = 0
                    this._GenINFO[202][floor(this._DN2)] = 0
                    this._TRIGGEREDtext = "c" + this._DN1
                    this._customEvent_CavernStuffz3()
                    this._TRIGGEREDtext = "c" + this._DN2
                    this._customEvent_CavernStuffz3()
            if this._GenINFO[193] == 3 and this._GenINFO[210] == 0:
                this._DN1 = floor((getMouseX() - 327) / 103)
                if getMouseY() > 151
                    and getMouseY() < 253
                    and this._DN1 >= 0
                    and this._DN1 < 3:
                    this._GenINFO[193] = 3.1
                    this._DN3 = this._GenINFO[207][round(this._DN1 + 3)]
                    this._DN2 = this._GenINFO[207][floor(this._DN1)]
                    this._GenINFO[208][floor(this._DN2)] += this._DN3
                    i = 0
                    while i < 3:
                        s = i
                        i += 1
                        if s == this._DN1:
                            fadeImageTo(this._UIinventory15[67][round(103
                              + s)], 0, 1, Easing.expoIn)
                            AdjustImgInst("width", this._UIinventory15[67][round(103
                              + s)], 70)
                            AdjustImgInst("height", this._UIinventory15[67][round(103
                              + s)], 70)
                            GrowImgInstREAL(this._UIinventory15[67][round(103
                              + s)], 150, 150, 1, "Bounce Out")
                        else:
                            fadeImageTo(this._UIinventory15[67][round(103
                              + s)], 0, 0.4, Easing.linear)
                            GrowImgInstREAL(this._UIinventory15[67][round(103
                              + s)], 0, 0, 1, "Normal Out")
                    this._GenINFO[209] = round(this._GenINFO[209] - 1)
                    if this._GenINFO[209] >= 1:
                        runLater(1200, this.actor):
                            this._GenINFO[193] = 3
                            this._TRIGGEREDtext = "f3"
                            this._customEvent_CavernStuffz3()
                    else:
                        runLater(1000, this.actor):
                            this._TRIGGEREDtext = "f4"
                            this._customEvent_CavernStuffz3()
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 3
            and this._GenINFO[55] == 1
            and MenuType_value
            and MenuType2_value:
            if this._GenINFO[79] == 0.1
                and IsXYmouseWithinBounds(284, 670, 106, 146) == 1:
                spinImageTo(this._UIinventory15[50][11], 0, 0.25, Easing.linear)
                spinImageTo(this._UIinventory15[50][12], 0, 0.25, Easing.linear)
                if getMouseX() < 480:
                    this._GenINFO[79] = 0.2
                    AdjustImgInst("width", this._UIinventory15[50][11], 30)
                    AdjustImgInst("height", this._UIinventory15[50][11], 30)
                    GrowImgInstREAL(this._UIinventory15[50][11], 100, 100, 1, "Bounce Out")
                    runLater(1000, this.actor):
                        this._GenINFO[79] = 1
                        this._TRIGGEREDtext = "e3"
                        this._customEvent_CavernStuffz()
                    runLater(1250, this.actor):
                        this._GenINFO[79] = 1.1
                    this._GenINFO[88] = -1
                    this._GenINFO[78] = Holes("Bravery_MonsterHP", 0, 0)
                    if Holes("StudyBolaiaBonuses", 3, 99) == 1
                        and Holes("Bravery_MinDMG", 0, 0) >= this._GenINFO[78]:
                        this._GenINFO[77] = 0
                        this._GenINFO[127] += 1
                    else:
                        this._GenINFO[77] = this._GenINFO[78]
                    this._GenINFO[83][0] = 0
                    this._GenINFO[83][1] = 0
                    this._GenINFO[83][2] = 0
                    this._GenINFO[83][3] = 0
                    this._GenINFO[83][4] = 0
                    this._GenINFO[83][5] = 0
                    this._GenINFO[83][6] = 0
                    this._GenINFO[83][7] = 0
                    this._GenINFO[83][8] = 0
                    this._GenINFO[86][0] = 0
                    this._GenINFO[86][1] = 0
                    this._GenINFO[86][2] = 0
                    this._GenINFO[86][3] = 0
                    this._GenINFO[86][4] = 0
                    this._GenINFO[86][5] = 0
                    this._GenINFO[86][6] = 0
                    this._GenINFO[86][7] = 0
                    this._GenINFO[86][8] = 0
                    this._GenINFO[86][9] = 0
                    this._GenINFO[86][10] = 0
                    this._GenINFO[86][11] = 0
                    this._GenINFO[86][12] = 0
                    this._GenINFO[86][13] = 0
                    this._GenINFO[86][14] = 0
                    this._GenINFO[86][15] = 0
                    this._GenINFO[86][16] = 0
                    this._GenINFO[86][17] = 0
                    this._GenINFO[92] = this._GenINFO[89]
                else:
                    for s in range(10):
                        if this._GenINFO[84][s] > 0:
                            save.Holes[15][s] += this._GenINFO[84][s]
                    i = 0
                    while i < floor(this._GenINFO[84][10]):
                        s = [i++]
                        runLater(1000 * (1 + 0.2
                          * s[0]), this.actor) with t = s given i:
                            save.Holes[7][3] = round(save.Holes[7][3] + 1)
                            this._DN1 = Holes("createOpal", round((480
                              - 51.5 * (this._GenINFO[84][10] - 1))
                              + 103 * t[0]), 152)
                    this._GenINFO[79] = 0.25
                    n = len(this._UIinventory15[50])
                    for s in range(n):
                        if this._UIinventory15On[50][s] == 1:
                            fadeImageTo(this._UIinventory15[50][s], 0, 1, Easing.linear)
                    runLater(1500, this.actor) given t:
                        for n in range(len(this._UIinventory15[50])):
                            if this._UIinventory15On[50][n] == 1:
                                removeImage(this._UIinventory15[50][n])
                                this._UIinventory15On[50][n] = 0
                        this._GenINFO[75] = CustomLists.HolesInfo[36][randomInt(0, 18)]
                        t = 0
                        while t < len(str(this._GenINFO[75])):
                            n = [t++]
                            runLater(30 * n[0], this.actor) with t = n:
                                if len(str(this._GenINFO[74])) == t[0]:
                                    this._GenINFO[74] = str(this._GenINFO[74])
                                      + str(this._GenINFO[75]).charAt(t[0])
                    runLater(3000, this.actor):
                        this._GenINFO[55] = 0
                        this._GenINFO[79] = 0
                        this._GenINFO[127] = 0
                this._TRIGGEREDtext = "e2"
                this._customEvent_CavernStuffz()
            if this._GenINFO[79] == 1.1:
                this._DN1 = floor(
                    (
                        getMouseX()
                        - round(430 - 51.5 * (Holes("Bravery_SwordsOwned", 0, 0) - 1))
                    ) / 103
                )
                if getMouseY() > 151
                    and getMouseY() < 253
                    and this._DN1 >= 0
                    and this._DN1 < Holes("Bravery_SwordsOwned", 0, 0):
                    if this._GenINFO[83][floor(this._DN1)] == 0
                        and this._DN1 != this._GenINFO[88]:
                        this._GenINFO[83][floor(this._DN1)] = Holes("Bravery_MinDMG", 0, 0)
                          + (Holes("Bravery_MaxDMG", 0, 0) - Holes("Bravery_MinDMG", 0, 0))
                          * randomFloat()
                        this._GenINFO[86][round(this._DN1)] = 0
                        this._GenINFO[86][round(9
                          + this._DN1)] = randomFloatBetween(0.3, 0.8)
                        GrowImgInstREAL(this._UIinventory15[50][round(13
                          + this._DN1)], 0, 0, 1.3, "Normal Out")
                        spinImageTo(this._UIinventory15[50][round(13
                          + this._DN1)], 360, 1.3, Easing.quadOut)
                        this._GenINFO[88] = this._DN1
                    elif this._GenINFO[86][floor(this._DN1)] > 2
                        and this._GenINFO[89] > 0
                        and this._DN1 == this._GenINFO[88]:
                        this._GenINFO[77] = min(this._GenINFO[78], this._GenINFO[77]
                          - -1 * this._GenINFO[83][floor(this._DN1)])
                        this._GenINFO[83][floor(this._DN1)] = Holes("Bravery_MinDMG", 0, 0)
                          + (Holes("Bravery_MaxDMG", 0, 0) - Holes("Bravery_MinDMG", 0, 0))
                          * randomFloat()
                        this._GenINFO[86][round(this._DN1)] = 0
                        this._GenINFO[86][round(9
                          + this._DN1)] = randomFloatBetween(0.2, 1)
                        GrowImgInstREAL(this._UIinventory15[50][round(13
                          + this._DN1)], 0, 0, 1.3, "none")
                        this._UIinventory15[50][round(13 + this._DN1)].set_alpha(0)
                        this._UIinventory15[50][round(13 + this._DN1)].set_rotation(0)
                        moveImageTo(
                            this._UIinventory15[50][round(13 + this._DN1)],
                            round(450 - 51.5 * (Holes("Bravery_SwordsOwned", 0, 0) - 1)
                              + 103 * this._DN1), 158, 0.01, Easing.linear
                        )
                        fadeImageTo(this._UIinventory15[50][round(13
                          + this._DN1)], 1, 0.2, Easing.linear)
                        spinImageTo(this._UIinventory15[50][round(13
                          + this._DN1)], 360, 1.3, Easing.quadOut)
                        this._GenINFO[89] = round(this._GenINFO[89] - 1)
            if this._GenINFO[79] == 2:
                this._DN1 = floor((getMouseX() - 327) / 103)
                if getMouseY() > 151
                    and getMouseY() < 253
                    and this._DN1 >= 0
                    and this._DN1 < 3:
                    this._GenINFO[79] = 2.2
                    this._DN3 = this._GenINFO[91][round(this._DN1 + 3)]
                    this._DN2 = this._GenINFO[91][floor(this._DN1)]
                    this._GenINFO[84][floor(this._DN2)] += this._DN3
                    i = 0
                    while i < 3:
                        s = i
                        i += 1
                        if s == this._DN1:
                            fadeImageTo(this._UIinventory15[50][round(55
                              + s)], 0, 1.1, Easing.expoIn)
                            AdjustImgInst("width", this._UIinventory15[50][round(55
                              + s)], 70)
                            AdjustImgInst("height", this._UIinventory15[50][round(55
                              + s)], 70)
                            GrowImgInstREAL(this._UIinventory15[50][round(55
                              + s)], 150, 150, 1, "Bounce Out")
                        else:
                            fadeImageTo(this._UIinventory15[50][round(55
                              + s)], 0, 0.4, Easing.linear)
                            GrowImgInstREAL(this._UIinventory15[50][round(55
                              + s)], 0, 0, 0.6, "Normal Out")
                    runLater(1100, this.actor) given t:
                        this._TRIGGEREDtext = "e6"
                        this._customEvent_CavernStuffz()
                        runLater(300, this.actor) given t:
                            this._GenINFO[76] = round(this._GenINFO[76] + 1)
                            this._GenINFO[79] = 0
                            if Holes("StudyBolaiaBonuses", 3, 99) == 1
                                and Holes("Bravery_MinDMG", 0, 0) >= Holes("Bravery_MonsterHP", 0, 0):
                                this._GenINFO[79] = 0.2
                                runLater(100, this.actor):
                                    this._GenINFO[79] = 1
                                    this._TRIGGEREDtext = "e3"
                                    this._customEvent_CavernStuffz()
                                runLater(200, this.actor):
                                    this._GenINFO[79] = 1.1
                                this._GenINFO[88] = -1
                                this._GenINFO[78] = Holes("Bravery_MonsterHP", 0, 0)
                                this._GenINFO[77] = 0
                                this._GenINFO[127] += 1
                                this._GenINFO[83][0] = 0
                                this._GenINFO[83][1] = 0
                                this._GenINFO[83][2] = 0
                                this._GenINFO[83][3] = 0
                                this._GenINFO[83][4] = 0
                                this._GenINFO[83][5] = 0
                                this._GenINFO[83][6] = 0
                                this._GenINFO[83][7] = 0
                                this._GenINFO[83][8] = 0
                                this._GenINFO[86][0] = 0
                                this._GenINFO[86][1] = 0
                                this._GenINFO[86][2] = 0
                                this._GenINFO[86][3] = 0
                                this._GenINFO[86][4] = 0
                                this._GenINFO[86][5] = 0
                                this._GenINFO[86][6] = 0
                                this._GenINFO[86][7] = 0
                                this._GenINFO[86][8] = 0
                                this._GenINFO[86][9] = 0
                                this._GenINFO[86][10] = 0
                                this._GenINFO[86][11] = 0
                                this._GenINFO[86][12] = 0
                                this._GenINFO[86][13] = 0
                                this._GenINFO[86][14] = 0
                                this._GenINFO[86][15] = 0
                                this._GenINFO[86][16] = 0
                                this._GenINFO[86][17] = 0
                                this._GenINFO[92] = this._GenINFO[89]
                            else:
                                this._TRIGGEREDtext = "e1"
                                this._customEvent_CavernStuffz()
                                runLater(200, this.actor):
                                    this._GenINFO[79] = 0.1
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 9
            and this._GenINFO[55] == 1
            and MenuType_value
            and MenuType2_value:
            if this._GenINFO[139] == 0.1:
                this._DN1 = -1
                if this._GenINFO[135] >= 1:
                    if IsXYmouseWithinBounds(505, 660, 119, 161) == 1:
                        this._DN1 = 0
                    if IsXYmouseWithinBounds(505, 660, 161, 203) == 1:
                        this._DN1 = 1
                    if IsXYmouseWithinBounds(505, 660, 203, 245) == 1:
                        this._DN1 = 2
                else:
                    if IsXYmouseWithinBounds(505, 660, 142, 184) == 1:
                        this._DN1 = 0
                    if IsXYmouseWithinBounds(505, 660, 187, 229) == 1:
                        this._DN1 = 1
                if this._DN1 == 0:
                    if "coincheck" == HolesInfo_entry.split("|")[5]
                        and this._GenINFO[133] < abs(RunCodeOfTypeXforThingY("JusticeAccept", "c")):
                        this._DN1 = -1
                    if "popcheck" == HolesInfo_entry.split("|")[5]
                        and this._GenINFO[134] < abs(RunCodeOfTypeXforThingY("JusticeAccept", "h")):
                        this._DN1 = -1
                    if "chestcheck" == HolesInfo_entry.split("|")[5]
                        and this._GenINFO[140] < abs(RunCodeOfTypeXforThingY("JusticeAccept", "r")):
                        this._DN1 = -1
                    if "dismisscheck" == HolesInfo_entry.split("|")[5]
                        and this._GenINFO[135] <= 0:
                        this._DN1 = -1
                    if "RejectTimmyDeal" in this._GenINFO[143]
                        and HolesInfo_entry.split("|")[0] == 0:
                        this._DN1 = -1
                    if "NoApprove" in this._GenINFO[143]:
                        this._DN1 = -1
                if this._DN1 == 2
                    and "noDismissDeath" in this._GenINFO[143]
                    and HolesInfo_entry.split("|")[0] == 4:
                    this._DN1 = -1
                if this._DN1 != -1:
                    this._GenINFO[139] = 0.5
                    if this._DN1 == 2:
                        runLater(1700, this.actor):
                            if this._GenINFO[139] == 0.5:
                                this._GenINFO[139] = 0.05
                                this._GenINFO[131] = round(this._GenINFO[131] + 1)
                                this._TRIGGEREDtext = "f1"
                                this._customEvent_CavernStuffz2()
                    else:
                        runLater(2800, this.actor):
                            if this._GenINFO[139] == 0.5:
                                this._GenINFO[139] = 0.05
                                this._GenINFO[131] = round(this._GenINFO[131] + 1)
                                this._TRIGGEREDtext = "f1"
                                this._customEvent_CavernStuffz2()
                    runLater(500, this.actor) given t:
                        if this._GenINFO[132] <= 0:
                            this._GenINFO[139] = 2
                            runLater(2500, this.actor) given t:
                                if this._GenINFO[139] == 2:
                                    if this._GenINFO[140] >= 1:
                                        this._GenINFO[139] = 2.5
                                        this._TRIGGEREDtext = "f2"
                                        this._customEvent_CavernStuffz2()
                                        runLater(1000, this.actor):
                                            this._TRIGGEREDtext = "f3"
                                            this._customEvent_CavernStuffz2()
                                    else:
                                        this._TRIGGEREDtext = "f4"
                                        this._customEvent_CavernStuffz2()
                    for s in range(30):
                        if this._UIinventory15On[51][round(14 + s)] == 1:
                            fadeImageTo(this._UIinventory15[51][round(14
                              + s)], 0, 0.5, Easing.linear)
                    GrowImgInstREAL(this._UIinventory15[51][round(3
                      + this._DN1)], 150, 150, 1, "Bounce Out")
                    if this._UIinventory15On[51][3] == 1:
                        if this._DN1 == 0:
                            fadeImageTo(this._UIinventory15[51][3], 0, 0.6, Easing.quadIn)
                        else:
                            fadeImageTo(this._UIinventory15[51][3], 0, 0.4, Easing.quadOut)
                    if this._UIinventory15On[51][4] == 1:
                        if this._DN1 == 1:
                            fadeImageTo(this._UIinventory15[51][4], 0, 0.6, Easing.quadIn)
                        else:
                            fadeImageTo(this._UIinventory15[51][4], 0, 0.4, Easing.quadOut)
                    if this._UIinventory15On[51][5] == 1:
                        if this._DN1 == 2:
                            fadeImageTo(this._UIinventory15[51][5], 0, 0.6, Easing.quadIn)
                        else:
                            fadeImageTo(this._UIinventory15[51][5], 0, 0.4, Easing.quadOut)
                    if this._DN1 == 0:
                        if this._GenINFO[141] == 2:
                            i = this._GenINFO[143]
                            i.StudentLoanInvest = abs(RunCodeOfTypeXforThingY("JusticeAccept", "c"))
                        if this._GenINFO[141] == 34:
                            i = this._GenINFO[143]
                            i.ScripticusLoan = abs(RunCodeOfTypeXforThingY("JusticeAccept", "c"))
                        if this._GenINFO[141] == 36:
                            i = this._GenINFO[143]
                            i.TimeBizInvestQ = abs(RunCodeOfTypeXforThingY("JusticeAccept", "c"))
                            this._GenINFO[143].TimeBizInvestT = 15
                        if this._GenINFO[141] == 63:
                            this._GenINFO[143].NoApprove = 3
                        if this._GenINFO[141] == 62:
                            this._GenINFO[143].HandLaw = 1
                        if this._GenINFO[141] == 26:
                            this._GenINFO[143].BeanLoan = this._GenINFO[133]
                            this._GenINFO[133] = 0
                        if this._GenINFO[141] == 27:
                            this._GenINFO[133] = floor(this._GenINFO[133] / 2)
                        if this._GenINFO[141] == 60 and randomInt(1, 3) == 1:
                            this._GenINFO[133] = round(this._GenINFO[133]
                              + abs(6 * RunCodeOfTypeXforThingY("JusticeAccept", "c")))
                        if this._GenINFO[141] == 58:
                            this._GenINFO[143].PermaPop = 1
                        if this._GenINFO[141] == 29:
                            this._GenINFO[143].BeanDeal = 2
                        if HolesInfo_entry.split("|")[0] == 13:
                            i = this._GenINFO[143]
                            i.DrinksHad = this._GenINFO[143].DrinksHad + 1
                        if this._GenINFO[141] == 43:
                            this._GenINFO[143].CryptoInvest = 15
                        if this._GenINFO[141] == 53:
                            this._GenINFO[143].RetireInvest = 10
                        if this._GenINFO[141] == 55:
                            this._GenINFO[143].ChestMag = 3
                        if randomFloat() >= 0.5:
                            if this._GenINFO[141] == 40:
                                this._GenINFO[133] = round(this._GenINFO[133]
                                  - 1.65 * RunCodeOfTypeXforThingY("JusticeAccept", "c"))
                            if this._GenINFO[141] == 41:
                                this._GenINFO[134] = round(this._GenINFO[134]
                                  - 1.65 * RunCodeOfTypeXforThingY("JusticeAccept", "h"))
                            if this._GenINFO[141] == 42:
                                this._GenINFO[140] = max(-2, round(this._GenINFO[140]
                                  - 3))
                            if this._GenINFO[141] == 54:
                                this._GenINFO[132] = max(-1, round(this._GenINFO[132]
                                  - 3))
                        if this._GenINFO[141] == 31:
                            this._GenINFO[143].RejectTimmyDeal = 1
                        if this._GenINFO[141] == 33 and this._GenINFO[132] >= 2:
                            this._GenINFO[132] = round(this._GenINFO[132] + -1)
                        if this._GenINFO[141] == 50:
                            this._GenINFO[143].ScareLegal = 1
                        if this._GenINFO[141] == 59
                            and "ScareLegal" in this._GenINFO[143]:
                            if "ScareLegal" in this._GenINFO[143]:
                                deletei.ScareLegal
                        if "ScripticusApprovePromise" in this._GenINFO[143]:
                            if "ScripticusApprovePromise" in this._GenINFO[143]:
                                deletei.ScripticusApprovePromise
                        if this._GenINFO[141] == 24:
                            this._GenINFO[143].ScripticusApprovePromise = 1
                        if this._GenINFO[141] == 3:
                            this._GenINFO[133] = round(this._GenINFO[133]
                              + 2 * this._GenINFO[134])
                            this._GenINFO[134] = 0
                        if "BeanDeal" in this._GenINFO[143]:
                            this._GenINFO[133] = round(this._GenINFO[133] + 4)
                        if this._GenINFO[141] == 64:
                            this._GenINFO[143].HaveMoreCoinsOrLoseHP = this._GenINFO[133]
                        if this._GenINFO[141] == 65:
                            this._GenINFO[133] = ceil(this._GenINFO[133]
                              + 0.3 * this._GenINFO[134])
                            this._GenINFO[134] = ceil(this._GenINFO[134]
                              - 0.2 * this._GenINFO[134])
                        if this._GenINFO[141] == 66:
                            this._GenINFO[134] = ceil(this._GenINFO[134]
                              + min(this._GenINFO[134] / 3, 0.3 * this._GenINFO[133]))
                            this._GenINFO[133] = ceil(this._GenINFO[133]
                              - 0.2 * this._GenINFO[133])
                        if this._GenINFO[141] == 72:
                            this._GenINFO[143].lifeInsurance = 1
                        if this._GenINFO[141] == 74:
                            this._GenINFO[143].popularityExample = this._GenINFO[134]
                            this._GenINFO[134] = 1
                        if this._GenINFO[141] == 75:
                            i = this._GenINFO[143]
                            i.PoppyLoan = abs(RunCodeOfTypeXforThingY("JusticeAccept", "c"))
                        if this._GenINFO[141] == 80:
                            if randomFloat() >= 0.7:
                                this._GenINFO[140] = round(this._GenINFO[140] + 2)
                            elif randomFloat() >= 0.1:
                                this._GenINFO[140] = round(this._GenINFO[140] + 3)
                            elif randomFloat() >= 0.5:
                                this._GenINFO[135] = round(this._GenINFO[135] + 2)
                            else:
                                this._GenINFO[133] = round(this._GenINFO[133] + 2)
                        if this._GenINFO[141] == 85:
                            this._GenINFO[143].noDismissDeath = 1
                        if this._GenINFO[141] == 86:
                            this._GenINFO[143].RupieMagicz = this._GenINFO[133]
                            this._GenINFO[133] = ceil(this._GenINFO[134])
                            this._GenINFO[134] = ceil(this._GenINFO[143].RupieMagicz)
                            if "RupieMagicz" in this._GenINFO[143]:
                                deletei.RupieMagicz
                        if this._GenINFO[141] >= 65 and this._GenINFO[141] <= 69:
                            i = this._GenINFO[143]
                            i.RupieMagicz = this._GenINFO[143].RupieMagicz + 1
                        if this._GenINFO[141] >= 81 and this._GenINFO[141] <= 84:
                            i = this._GenINFO[143]
                            i.TimmyIceCream = round(this._GenINFO[143].TimmyIceCream
                              + 1)
                        if this._GenINFO[141] == 84:
                            Reg_ach_add_status(311, 1)
                        spinImageTo(this._UIinventory15[51][2], -80, 0.5, Easing.expoOut)
                        runLater(500, this.actor) given i:
                            spinImageTo(this._UIinventory15[51][2], 0, 0.5, Easing.expoIn)
                            runLater(550, this.actor) given i:
                                startShakingScreen(0.005, 0.2)
                                spinImageTo(this._UIinventory15[51][2], -10, 0.1, Easing.linear)
                                runLater(100, this.actor):
                                    spinImageTo(this._UIinventory15[51][2], 0, 0.1, Easing.linear)
                        runLater(200, this.actor) given i:
                            GrowImgInstREAL(this._UIinventory15[51][6], 400, 200, 0.2, "none")
                            runLater(200, this.actor) given i:
                                GrowImgInstREAL(this._UIinventory15[51][6], 300, 300, 0.2, "no")
                                moveImageBy(this._UIinventory15[51][6], 0, -40, 0.5, Easing.quadOut)
                                runLater(500, this.actor) given i:
                                    moveImageBy(this._UIinventory15[51][6], 0, 40, 0.5, Easing.quadIn)
                                    fadeImageTo(this._UIinventory15[51][6], 0, 1.4, Easing.expoIn)
                                    runLater(500, this.actor):
                                        GrowImgInstREAL(this._UIinventory15[51][6], -300, 300, 0.2, "none")
                                        moveImageBy(this._UIinventory15[51][6], 70, 0, 1.2, Easing.linear)
                        this._DT1 = "m,c,h,d,r"
                        for index4 in range(len(this._DT1.split(","))):
                            this._GenINFO[round(132
                              + index4 + 4 * floor(index4
                              / 4))] = round(RunCodeOfTypeXforThingY("JusticeAccept", str(this._DT1.split(",")[index4]))
                              + this._GenINFO[round(132
                              + index4 + 4 * floor(index4 / 4))])
                    elif this._DN1 == 1:
                        moveImageTo(this._UIinventory15[51][2], 730, 80, 0.5, Easing.quadOut)
                        spinImageTo(this._UIinventory15[51][2], -70, 0.6, Easing.quadOut)
                        runLater(800, this.actor) given i:
                            spinImageTo(this._UIinventory15[51][2], 0, 0.4, Easing.expoIn)
                            runLater(400, this.actor) given i:
                                GrowImgInstREAL(this._UIinventory15[51][6], 500, 100, 0.9, "Strong Out")
                                fadeImageTo(this._UIinventory15[51][6], 0, 1.2, Easing.expoIn)
                                runLater(300, this.actor):
                                    moveImageTo(this._UIinventory15[51][2], 251, 115, 0.6, Easing.quadOut)
                        this._DT1 = "m,c,h,d,r"
                        for index5 in range(len(this._DT1.split(","))):
                            this._GenINFO[round(132
                              + index5 + 4 * floor(index5
                              / 4))] = round(RunCodeOfTypeXforThingY("JusticeReject", str(this._DT1.split(",")[index5]))
                              + this._GenINFO[round(132
                              + index5 + 4 * floor(index5 / 4))])
                        if "ScripticusApprovePromise" in this._GenINFO[143]:
                            this._GenINFO[132] = round(this._GenINFO[132] + -1)
                            if "ScripticusApprovePromise" in this._GenINFO[143]:
                                deletei.ScripticusApprovePromise
                        if HolesInfo_entry.split("|")[0] == 0:
                            i = this._GenINFO[143]
                            i.TimmyRejections = this._GenINFO[143].TimmyRejections + 1
                            if "RejectTimmyDeal" in this._GenINFO[143]:
                                if "RejectTimmyDeal" in this._GenINFO[143]:
                                    deletei.RejectTimmyDeal
                        if "BeanDeal" in this._GenINFO[143]:
                            i = this._GenINFO[143]
                            i.BeanDeal = round(this._GenINFO[143].BeanDeal + -1)
                            if this._GenINFO[143].BeanDeal == 0:
                                this._GenINFO[134] = 0
                                if "BeanDeal" in this._GenINFO[143]:
                                    deletei.BeanDeal
                    elif this._DN1 == 2:
                        this._GenINFO[135] = round(this._GenINFO[135] - 1)
                        GrowImgInstREAL(this._UIinventory15[51][6], -300, 300, 0.2, "none")
                        fadeImageTo(this._UIinventory15[51][6], 0, 1.2, Easing.quadIn)
                        moveImageBy(this._UIinventory15[51][6], 80, 0, 1.2, Easing.linear)
                        if this._GenINFO[141] == 15:
                            this._GenINFO[132] = round(this._GenINFO[132] + -1)
                        if this._GenINFO[141] == 28:
                            this._GenINFO[140] = round(this._GenINFO[140] + 1)
                        if "ScripticusApprovePromise" in this._GenINFO[143]:
                            this._GenINFO[132] = round(this._GenINFO[132] + -1)
                            if "ScripticusApprovePromise" in this._GenINFO[143]:
                                deletei.ScripticusApprovePromise
                        if "BeanDeal" in this._GenINFO[143]:
                            if "BeanDeal" in this._GenINFO[143]:
                                deletei.BeanDeal
                        if HolesInfo_entry.split("|")[0] == 0
                            and "RejectTimmyDeal" in this._GenINFO[143]:
                            if "RejectTimmyDeal" in this._GenINFO[143]:
                                deletei.RejectTimmyDeal
                    for s in range(5):
                        this._GenINFO[round(132
                          + s + 5 * floor(s / 4))] = round(max(0, this._GenINFO[round(132
                          + s + 5 * floor(s / 4))]))
                    if "PermaPop" in this._GenINFO[143]:
                        this._GenINFO[134] = max(5, this._GenINFO[134])
            if this._GenINFO[139] == 2.5:
                this._DN1 = floor((getMouseX() - 327) / 103)
                if getMouseY() > 151
                    and getMouseY() < 253
                    and this._DN1 >= 0
                    and this._DN1 < 3:
                    this._GenINFO[139] = 2.6
                    this._DN3 = this._GenINFO[138][round(this._DN1 + 3)]
                    this._DN2 = this._GenINFO[138][floor(this._DN1)]
                    this._GenINFO[136][floor(this._DN2)] += this._DN3
                    i = 0
                    while i < 3:
                        s = i
                        i += 1
                        if s == this._DN1:
                            fadeImageTo(this._UIinventory15[51][round(10
                              + s)], 0, 1, Easing.expoIn)
                            AdjustImgInst("width", this._UIinventory15[51][round(10
                              + s)], 70)
                            AdjustImgInst("height", this._UIinventory15[51][round(10
                              + s)], 70)
                            GrowImgInstREAL(this._UIinventory15[51][round(10
                              + s)], 150, 150, 1, "Bounce Out")
                        else:
                            fadeImageTo(this._UIinventory15[51][round(10
                              + s)], 0, 0.4, Easing.linear)
                            GrowImgInstREAL(this._UIinventory15[51][round(10
                              + s)], 0, 0, 1, "Normal Out")
                    this._GenINFO[140] = round(this._GenINFO[140] - 1)
                    if this._GenINFO[140] >= 1:
                        runLater(1200, this.actor):
                            this._GenINFO[139] = 2.5
                            this._TRIGGEREDtext = "f3"
                            this._customEvent_CavernStuffz2()
                    else:
                        runLater(1000, this.actor):
                            this._TRIGGEREDtext = "f4"
                            this._customEvent_CavernStuffz2()
```

**Uses:** `AdjustImgInst`, `GrowImgInstREAL`, `Holes`, `IsXYmouseWithinBounds`, `Reg_ach_add_status`, `RunCodeOfTypeXforThingY`, `_customEvent_CavernStuffz`, `_customEvent_CavernStuffz2`, `_customEvent_CavernStuffz3`, `charAt`, `getY`, `indexOf`, `set_alpha`, `set_rotation`, `split`  
**Reads:** `AttackSelected`, `CurrentMap`, `CustomLists`, `GetPlayersUsernames`, `Holes`, `MenuType`, `MenuType2`, `OtherPlayers`, `UserInfo`  

### _event_villagers

**Tables:** `HolesBuildings[*][2]`, `HolesInfo[*]`, `HolesInfo[*][*]`, `HolesInfo[40][*]`, `HolesInfo[50][*]`

```python
BuildCost_entry = floor(CustomLists.HolesInfo[40 = BuildCost][floor(this._GenINFO[48])])
if this.wrapper.enabled and save.CurrentMap == 216:
    i = save.OtherPlayers
    if not (i[str(save.UserInfo[0])].getY() > 500):
        if IsXYmouseWithinBounds(535, 705, 225, 376) == 1
            and this._UIinventory15On[31] == 0
            and MovementBlocker() == 1
            and (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
            and save.MenuType2 == 0:
            if save.Holes[11][18] >= 2:
                this._TRIGGEREDtext = "d"
                this._customEvent_CavernStuffz()
                this._TRIGGEREDtext = "efg"
                this._customEvent_HoleStuffz()
                this._TRIGGEREDtext = "a"
                this._customEvent_CavernStuffz2()
        elif (IsXYmouseWithinBounds(66, 855, 41, 450) != 0 or (this._GenINFO[70] != 0 and getMouseY() < 45 or this._GenINFO[44] != 0 and getMouseX() > 850))
            and IsXYmouseWithinBounds(820, 867, 32, 79) != 1
            or this._UIinventory15On[31] != 1:
            if save.MenuType2 == 68:
                if IsXYmouseWithinBounds(82, 177, 73, 436) == 1:
                    this._DN1 = floor((getMouseY() - 73) / 46)
                    if this._DN1 < Holes("VillagersOwned", 0, 0)
                        and this._DN1 != this._GenINFO[42]:
                        this._GenINFO[42] = this._DN1
                        this._TRIGGEREDtext = "g"
                        this._customEvent_HoleStuffz()
                if IsXYmouseWithinBounds(780, 850, 110, 145) == 1
                    and this._GenINFO[49] == 0
                    and this._GenINFO[122] == 0:
                    if save.OptionsListAccount[312] == this._GenINFO[42]:
                        save.OptionsListAccount[312] = round(save.OptionsListAccount[312]
                          + 1)
                    if this._GenINFO[44] == 0:
                        this._GenINFO[44] = 0.6
                        moveImageTo(this._UIinventory15[41], 855, 60, 0.5, Easing.quadOut)
                        runLater(500, this.actor):
                            this._GenINFO[44] = 1
                    elif this._GenINFO[44] == 1:
                        this._GenINFO[44] = 0.4
                        moveImageTo(this._UIinventory15[41], 745, 60, 0.5, Easing.quadOut)
                        runLater(500, this.actor):
                            this._GenINFO[44] = 0
                if IsXYmouseWithinBounds(560, 626, 43, 70) == 1
                    and this._GenINFO[49] == 0
                    and this._GenINFO[122] == 0:
                    if this._GenINFO[69] > 0:
                        save.OptionsListAccount[313] = 1
                    if this._GenINFO[70] == 0:
                        if Holes("OpalsOwnedToInvest", 0, 0) == 0:
                            setFilterForImage(
                                this._UIinventory15[48][3],
                                createBrightnessFilter(-30)
                            )
                        setFilterForImage(
                            this._UIinventory15[48][2],
                            createBrightnessFilter(25)
                        )
                        this._GenINFO[70] = 0.6
                        for index in range(len(this._UIinventory15[48])):
                            if index != 0 and index != 2:
                                moveImageBy(this._UIinventory15[48][index], 0, -45, 0.5, Easing.quadOut)
                        runLater(500, this.actor):
                            this._GenINFO[70] = 1
                    elif this._GenINFO[70] == 1:
                        clearFiltersForImage(this._UIinventory15[48][2])
                        this._GenINFO[70] = 0.4
                        i = 0
                        while i < len(this._UIinventory15[48]):
                            s = i
                            i += 1
                            if s != 0 and s != 2:
                                moveImageBy(this._UIinventory15[48][s], 0, 45, 0.5, Easing.quadOut)
                        runLater(500, this.actor):
                            this._GenINFO[70] = 0
                            clearFiltersForImage(this._UIinventory15[48][3])
                if Holes("OpalsOwnedToInvest", 0, 0) > 0
                    and IsXYmouseWithinBounds(693, 769, 0, 41) == 1
                    and this._GenINFO[70] == 1
                    and this._GenINFO[178] < 27:
                    save.Holes[3][floor(this._GenINFO[42])] += 1
                    if Holes("OpalsOwnedToInvest", 0, 0) < 101
                        and round(3 + Holes("OpalsOwnedToInvest", 0, 0)) < len(this._UIinventory15[48]):
                        setOrderForImage(
                            this._UIinventory15[48][round(3
                              + Holes("OpalsOwnedToInvest", 0, 0))],
                            getOrderForImage(this._UIinventory15[34])
                        )
                        moveImageTo(
                            this._UIinventory15[48][round(3
                              + Holes("OpalsOwnedToInvest", 0, 0))], 722, 107, 1, Easing.quadOut
                        )
                        fadeImageTo(
                            this._UIinventory15[48][round(3
                              + Holes("OpalsOwnedToInvest", 0, 0))], 0, 0.94, Easing.expoIn
                        )
                        GrowImgInstREAL(
                            this._UIinventory15[48][round(3
                              + Holes("OpalsOwnedToInvest", 0, 0))], 0, 0, 1, "Strong In"
                        )
                    this._TRIGGEREDtext = "d"
                    this._customEvent_CavernStuffz()
                    if Holes("OpalsOwnedToInvest", 0, 0) <= 0:
                        setFilterForImage(
                            this._UIinventory15[48][3],
                            createBrightnessFilter(-30)
                        )
                this._GenINFO[178] = 0
                if this._GenINFO[42] == 1 and this._GenINFO[49] == 0:
                    if IsXYmouseWithinBounds(217, 801, 162, 346) == 1:
                        this._DN2 = round(
                            6 * floor(this._GenINFO[46])
                            + min(
                                11,
                                max(
                                    0,
                                    round(
                                        floor((getMouseX() - 212) / 99) + 6
                                        * floor((getMouseY() - 160) / 95)
                                    )
                                )
                            )
                        )
                        if this._DN2 == this._GenINFO[48]
                            or this._DN2 >= Holes("SchematicsAvailable", 0, 0)
                            and this._GenINFO[48] != -1:
                            this._GenINFO[48] = -1
                            this._UIinventory15[36][1].set_alpha(0)
                        elif this._DN2 < Holes("SchematicsAvailable", 0, 0):
                            this._GenINFO[48] = this._DN2
                            this._DRI = round(this._DN2 - 6 * floor(this._GenINFO[46]))
                            this._UIinventory15[36][1].set_alpha(1)
                            setXForImage(this._UIinventory15[36][1], round(208
                              + 99 * (this._DRI - 6 * floor(this._DRI / 6))))
                            setYForImage(this._UIinventory15[36][1], round(150
                              + 95 * floor(this._DRI / 6)))
                    if IsXYmouseWithinBounds(682, 820, 359, 410) == 1
                        and this._GenINFO[48] != -1
                        and Holes("CanWeAffordCreate", this._GenINFO[48], 0) == 1:
                        save.Holes[13][BuildCost_entry] = 1
                        save.Holes[9][floor(CustomLists.HolesBuildings[BuildCost_entry][2])] -= Holes("BuildCost", this._GenINFO[48], 0)
                        if str(CustomLists.HolesInfo[40 = BuildCost][floor(this._GenINFO[48])]) in ["27", "28", "29", "30", "31"]:
                            save.Holes[19][round(2
                              * (CustomLists.HolesInfo[40 = BuildCost][floor(this._GenINFO[48])]
                              - 25))] = 1
                        save.Holes[21][5] = 0
                        this._DN1 = Holes("CosSchBlt", -1, 0)
                if this._GenINFO[42] == 2
                    and IsXYmouseWithinBounds(211, 828, 159, 434) == 1:
                    _UIinventory15_value = this._UIinventory15[36][1].get_x()
                      / Engine.SCALE
                    _UIinventory15_value2 = this._UIinventory15[36][1].get_y()
                      / Engine.SCALE
                    if "-1,-1" != this._GenINFO[43]
                        and IsXYmouseWithinBounds(_UIinventory15_value, _UIinventory15_value + 301, _UIinventory15_value2, _UIinventory15_value2 + 144) == 1:
                        if IsXYmouseWithinBounds(104 + _UIinventory15_value, 194 + _UIinventory15_value, 98 + _UIinventory15_value2, 140 + _UIinventory15_value2) == 1
                            and Holes("CosmoPtsLeft", 0, 0) > 0
                            and (save.Holes[round(4 + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])] == 0 or save.Holes[round(4 + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])] < Holes("EnhanceMaxLV", str(this._GenINFO[43]).split(",")[0], str(this._GenINFO[43]).split(",")[1]) + 1 and Holes("CanWeEnhanceCosmo", 0, 0) == 1):
                            save.Holes[round(4 + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])] = round(save.Holes[round(4
                              + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])]
                              + 1)
                            if round(save.Holes[round(4 + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])]) == 1:
                                this._DN3 = round(_UIinventory15_value + 1)
                                this._DN4 = round(_UIinventory15_value2 + 1)
                                this._DT1 = str(this._GenINFO[43])
                                this._TRIGGEREDtext = "g"
                                this._customEvent_HoleStuffz()
                                this._UIinventory15[36][1].set_alpha(1)
                                setXForImage(this._UIinventory15[36][1], this._DN3)
                                setYForImage(this._UIinventory15[36][1], this._DN4)
                                this._GenINFO[43] = this._DT1
                                if round(save.Holes[round(4 + str(this._GenINFO[43]).split(",")[0])][floor(str(this._GenINFO[43]).split(",")[1])]) == 1:
                                    this._GenINFO[43] = "-1,-1"
                                    this._UIinventory15[36][1].set_alpha(0)
                        if "2,0" == this._GenINFO[43]
                            and IsXYmouseWithinBounds(403, 671, 267, 303) == 1:
                            if getMouseY() < 285:
                                this._DN1 = 29
                            elif Holes("CosmoBonusQTY", 2, 0) > 1:
                                this._DN1 = 30
                            else:
                                this._DN1 = 29
                            if getMouseX() < 536:
                                save.Holes[11][floor(this._DN1)] -= 1
                                if save.Holes[11][floor(this._DN1)] < 0:
                                    save.Holes[11][floor(this._DN1)] = max(0, min(save.Divinity[25], 10)
                                      - 1)
                            else:
                                save.Holes[11][floor(this._DN1)] += 1
                                if save.Holes[11][floor(this._DN1)] >= min(save.Divinity[25], 10):
                                    save.Holes[11][floor(this._DN1)] = 0
                    else:
                        this._DN1 = floor((getMouseX() - 212) / 209)
                        this._DT1 = "-1,-1"
                        this._DN3 = 32
                        for index2 in range(len(CustomLists.HolesInfo[round(2 + this._DN1)])):
                            BuildCost_entry = round(CustomLists.HolesInfo[round(2
                              + this._DN1)][round(2
                              * index2)])
                            if save.Holes[round(4 + this._DN1)][floor(max(0, index2 - 1))] > 0
                                or index2 == 0:
                                this._DN4 = DistanceEqn(
                                    getMouseX(), getMouseY(), BuildCost_entry
                                    + 22, round(CustomLists.HolesInfo[round(2
                                      + this._DN1)][round(1
                                      + 2 * index2)]) + (31
                                      - 8 * ceil(this._DN1
                                      / 2))
                                )
                                if this._DN4 < this._DN3:
                                    this._DN3 = this._DN4
                                    this._DT1 = this._DN1 + ("," + index2)
                                    this._DN4 = 53 + 3
                                      * ceil(index2 / 2)
                                      + BuildCost_entry
                                    if this._DN4 > 550:
                                        this._DN4 = -309 + BuildCost_entry
                                    setXForImage(this._UIinventory15[36][1], this._DN4)
                                    setYForImage(
                                        this._UIinventory15[36][1],
                                        max(206, min(302, round(CustomLists.HolesInfo[round(2 + this._DN1)][round(1 + 2 * index2)])
                                          - 42))
                                    )
                        if this._GenINFO[43] == this._DT1 or "-1,-1" == this._DT1:
                            this._GenINFO[43] = "-1,-1"
                            this._UIinventory15[36][1].set_alpha(0)
                        else:
                            this._GenINFO[43] = this._DT1
                            this._UIinventory15[36][1].set_alpha(1)
                if this._GenINFO[42] == 3:
                    for index3 in range(5):
                        if IsXYmouseWithinBounds(266, 365, 155 + 55 * index3, 201 + 55 * index3) == 1:
                            this._DRI = round(index3 + floor(this._GenINFO[120]))
                            if Holes("CanWeAffordMeasurement", this._DRI, 0) == 1:
                                save.Holes[9][floor(CustomLists.HolesInfo[50 = CanWeAffordMeasurement][floor(this._DRI)])] -= Holes("MeasurementCost", this._DRI, 0)
                                save.Holes[22][floor(this._DRI)] = round(save.Holes[22][floor(this._DRI)]
                                  + 1)
                if this._GenINFO[42] == 4:
                    this._DN1 = round(this._GenINFO[183])
                    if this._GenINFO[183] >= 1
                        and IsXYmouseWithinBounds(195, 231, 404, 448) == 1:
                        this._GenINFO[183] = round(this._GenINFO[183] - 1)
                    if this._GenINFO[183] < ceil((Holes("CavernsOwned", 0, 0) - 5) / 5)
                        and IsXYmouseWithinBounds(231, 260, 404, 448) == 1:
                        this._GenINFO[183] = round(this._GenINFO[183] + 1)
                    if this._DN1 != round(this._GenINFO[183]):
                        this._TRIGGEREDtext = "g"
                        this._customEvent_HoleStuffz()
                    i = 0
                    while i < 5:
                        s = i
                        i += 1
                        if s < len(this._UIinventory15[36])
                            and IsXYmouseWithinBounds(215 + 125 * s, 331 + 125 * s, 367, 400) == 1:
                            save.Holes[11][61] = round(s + 5 * this._GenINFO[183])
        else:
            save.MenuType2 = 0
            this._TRIGGEREDtext = "e"
            this._customEvent_HoleStuffz()
        this._GenINFO[49] = 0
        this._GenINFO[122] = 0
```

**Uses:** `DistanceEqn`, `GrowImgInstREAL`, `Holes`, `IsXYmouseWithinBounds`, `MovementBlocker`, `_customEvent_CavernStuffz`, `_customEvent_CavernStuffz2`, `_customEvent_HoleStuffz`, `getY`, `get_x`, `get_y`, `set_alpha`, `split`  
**Reads:** `AttackSelected`, `CurrentMap`, `CustomLists`, `Divinity`, `Holes`, `MenuType`, `MenuType2`, `OptionsListAccount`, `OtherPlayers`, `UserInfo`  

### init

**Tables:** `HolesInfo[38][*]`

```python
Lv0_entry = save.Lv0[0]
this.actor.anchorToScreen()
save.PixelHelperActor[25] = this.actor
createRecycledActor(
    getActorType(713), 0, 0, 0
)
this._FishDisp = 0
this._FeatherDisp = 0
this._Dayz = 1387
this._DRI2 = 0
this._GenINFO = []
if save.CurrentMap == 216:
    if save.Holes[1][0] == 0:
        save.Holes[1][0] = 1
        save.Holes[9][0] = 6.8
        save.Holes[11][11] = 60001
        save.Holes[11][25] = 7
    runLater(20, this.actor) given i:
        if save.Holes[11][18] == 0:
            save.Holes[11][18] = 1
            save.DummyText3 = "arm"
            createRecycledActor(
                getActorType(672), 397, 159, 0
            )
            runLater(8189.999999999999, this.actor):
                n = this.attributeTweens._Dayz
                if null == n:
                    (n = new TweenFloat()).doOnUpdate():
                        this._Dayz = n.value
                    this.attributeTweens._Dayz = n
                n.tween(this._Dayz, 0, Easing.expoOut, 5000)
            save.DummyText3 = "tribesman"
            save.DummyNumber5 = 0
            createRecycledActor(
                getActorType(672), 400, 318, 0
            )
            save.DummyText3 = "tribesman"
            save.DummyNumber5 = 1
            createRecycledActor(
                getActorType(672), 470, 318, 0
            )
            save.DummyText3 = "tribesman"
            save.DummyNumber5 = 2
            createRecycledActor(
                getActorType(672), 540, 318, 0
            )
            save.DummyText3 = "tribesman"
            save.DummyNumber5 = 3
            createRecycledActor(
                getActorType(672), 610, 318, 0
            )
            save.DummyText3 = "tribesman"
            save.DummyNumber5 = 4
            createRecycledActor(
                getActorType(672), 680, 318, 0
            )
            save.DummyText3 = "tribesman"
            save.DummyNumber5 = 5
            createRecycledActor(
                getActorType(672), 750, 318, 0
            )
        else:
            if save.Holes[11][18] < 2:
                save.Holes[11][18] = 2
            for index in range(floor(Holes("VillagersOwned", 0, 0))):
                save.DummyText3 = "tribesman"
                save.DummyNumber5 = CustomLists.HolesInfo[38][index]
                createRecycledActor(
                    getActorType(672), randomInt(334, 876), 318, 0
                )
        for s in range(4):
            if save.Holes[1][s] >= 1 and save.Holes[1][round(s + 1)] < 1:
                save.DummyText3 = "tribedown"
                save.DummyNumber5 = s
                if s == 0:
                    createRecycledActor(
                        getActorType(672), 700, 830, 0
                    )
                elif s == 1:
                    createRecycledActor(
                        getActorType(672), 823, 836, 0
                    )
                elif s == 2 or s == 3:
                    createRecycledActor(
                        getActorType(672), 633, 829, 0
                    )
        save.DummyText3 = "Blob1"
        save.DummyNumber5 = 0
        createRecycledActor(
            getActorType(672), 553, 830, 0
        )
        save.DummyText3 = "Blob2"
        save.DummyNumber5 = 5
        createRecycledActor(
            getActorType(672), 329, 830, 0
        )
        save.DummyText3 = "Blob3"
        save.DummyNumber5 = 10
        createRecycledActor(
            getActorType(672), 552, 824, 0
        )
    runPeriodically(200, this.actor):
        this._GenINFO[73] += 0.2
        if save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 15
            and Holes("CavernsOwned", 0, 0) >= 16:
            if Holes2("FountainBar_DoWeHave", 0, 0) == 1:
                save.Holes[33][0] += 0.2
                    * Holes2("FountainBar_Speed", 0, 0)
                    * Holes2("FountainBar_ActiveSpdMulti", 0, 0)
            if Holes2("FountainBar_DoWeHave", 1, 0) == 1:
                save.Holes[33][1] += 0.2
                    * Holes2("FountainBar_Speed", 1, 0)
                    * Holes2("FountainBar_ActiveSpdMulti", 0, 0)
            if Holes2("FountainBar_DoWeHave", 2, 0) == 1:
                save.Holes[33][2] += 0.2
                    * Holes2("FountainBar_Speed", 2, 0)
                    * Holes2("FountainBar_ActiveSpdMulti", 0, 0)
else:
    runPeriodically(5000, this.actor):
        this._GenINFO[73] += 5
if save.CurrentMap == 42:
    runPeriodically(1000, this.actor):
        if save.OptionsListAccount[254] > 0:
            save.OptionsListAccount[253] += (Summoning("OwlFeatherRate", 0, 0)
              + Summoning("OwlFeatherShinyGen", 1, 0))
            save.OptionsListAccount[263] += Summoning("OwlFeatherRate", 0, 0)
            n = this.attributeTweens._FeatherDisp
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._FeatherDisp = n.value
                this.attributeTweens._FeatherDisp = n
            n.tween(
                this._FeatherDisp,
                save.OptionsListAccount[253], Easing.linear, 1000
            )
            this._GenINFO[11] = 1
            runLater(100, this.actor):
                this._GenINFO[11] += -0.1
            runLater(200, this.actor):
                this._GenINFO[11] += -0.1
            runLater(300.00000000000006, this.actor):
                this._GenINFO[11] += -0.1
            runLater(400, this.actor):
                this._GenINFO[11] += -0.1
            runLater(500, this.actor):
                this._GenINFO[11] += -0.1
            runLater(600.0000000000001, this.actor):
                this._GenINFO[11] += -0.1
            runLater(700.0000000000001, this.actor):
                this._GenINFO[11] += -0.1
            runLater(800, this.actor):
                this._GenINFO[11] += -0.1
            runLater(900, this.actor):
                this._GenINFO[11] += -0.1
else:
    runPeriodically(1000, this.actor):
        if save.OptionsListAccount[254] > 0:
            save.OptionsListAccount[253] += (Summoning("OwlFeatherRate", 0, 0)
              + Summoning("OwlFeatherShinyGen", 1, 0))
            save.OptionsListAccount[263] += Summoning("OwlFeatherRate", 0, 0)
            if save.MenuType2 == 64:
                n = this.attributeTweens._FeatherDisp
                if null == n:
                    (n = new TweenFloat()).doOnUpdate():
                        this._FeatherDisp = n.value
                    this.attributeTweens._FeatherDisp = n
                n.tween(
                    this._FeatherDisp,
                    save.OptionsListAccount[253], Easing.linear, 1000
                )
                this._GenINFO[11] = 1
                runLater(100, this.actor):
                    this._GenINFO[11] += -0.1
                runLater(200, this.actor):
                    this._GenINFO[11] += -0.1
                runLater(300.00000000000006, this.actor):
                    this._GenINFO[11] += -0.1
                runLater(400, this.actor):
                    this._GenINFO[11] += -0.1
                runLater(500, this.actor):
                    this._GenINFO[11] += -0.1
                runLater(600.0000000000001, this.actor):
                    this._GenINFO[11] += -0.1
                runLater(700.0000000000001, this.actor):
                    this._GenINFO[11] += -0.1
                runLater(800, this.actor):
                    this._GenINFO[11] += -0.1
                runLater(900, this.actor):
                    this._GenINFO[11] += -0.1
if save.CurrentMap == 73:
    runPeriodically(50, this.actor):
        if save.OptionsListAccount[268] > 0:
            save.OptionsListAccount[288] += 0.05 * Summoning("RooCatchRate", 0, 0)
        if save.OptionsListAccount[270] > 0:
            save.OptionsListAccount[289] += 0.05 * Summoning("RooCatchRate_S", 0, 0)
        if save.OptionsListAccount[279] > 0:
            save.OptionsListAccount[305] += 0.05 * Summoning("RooCatchRate_T", 0, 0)
        this._GenINFO[30] = min(800, this._GenINFO[30] + 0.05)
else:
    runPeriodically(1000, this.actor) given t:
        if save.MenuType2 == 65:
            for index2 in range(20):
                runLater(50 * index2, this.actor):
                    if save.OptionsListAccount[268] > 0:
                        save.OptionsListAccount[288] += 0.05
                          * Summoning("RooCatchRate", 0, 0)
                    if save.OptionsListAccount[270] > 0:
                        save.OptionsListAccount[289] += 0.05
                          * Summoning("RooCatchRate_S", 0, 0)
                    if save.OptionsListAccount[279] > 0:
                        save.OptionsListAccount[305] += 0.05
                          * Summoning("RooCatchRate_T", 0, 0)
                    this._GenINFO[30] = min(800, this._GenINFO[30] + 0.05)
        else:
            if save.OptionsListAccount[268] > 0:
                save.OptionsListAccount[288] += Summoning("RooCatchRate", 0, 0)
            if save.OptionsListAccount[270] > 0:
                save.OptionsListAccount[289] += Summoning("RooCatchRate_S", 0, 0)
            if save.OptionsListAccount[279] > 0:
                save.OptionsListAccount[305] += Summoning("RooCatchRate_T", 0, 0)
            this._GenINFO[30] = min(800, this._GenINFO[30] + 1)
this._GenINFO.push(1)
for n in range(8):
    if not (save.OptionsListAccount[263] >= Summoning("OwlNextUpgReq", n, 0)):
        break
    this._GenINFO[0] = n + 2
this._GenINFO.push(0)
this._GenINFO.push("çêÙæÎîßÿö")
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[4].push(1)
this._GenINFO[4].push(1)
this._GenINFO[4].push(1)
this._GenINFO[4].push(1)
this._GenINFO[4].push(1)
this._GenINFO[4].push(1)
this._GenINFO[4].push(1)
this._GenINFO[4].push(1)
this._GenINFO[4].push(1)
this._GenINFO.push(-1)
this._GenINFO.push("Maple,Amethyst,Frostraven,Phoenix,Obsidian,Evergreen,Pristine,Lavathian,Midas,Fractal")
this._GenINFO.push("Multiplies_all_Feather_generation_by_10x._Multiplicative,_so_extra_powerful!|Boosts_all_of_Orion's_Bonuses_by_double_their_base_amount.|All_upgrades_cost_1%_less_feathers_per_LV_of_Feather_Generation.|Instead_of_double,_all_of_Orion's_Bonuses_are_now_triple.|The_Feather_Cheapener_upgrades_now_give_+2_and_+4_Feathers/sec_each_LV,_respectively.|Forget_triple,_Orion's_Bonuses_are_now_quadruple!|The_upgrade_Feather_Restart_now_gives_a_5x_feather_bonus_instead_of_the_previous_3x.|Quadruple?_Pfft_more_like_Noobruple,_Orion's_Bonuses_are_now_Quintuple_as_big,_that's_5x!|The_cost_of_Feather_Generation_upgrade_now_goes_up_25%_slower.|Orion's_bonuses_are_now_{x_higher_than_they_were_at_first.")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(10)
this._GenINFO.push(0)
this._GenINFO.push(1)
for n in range(11):
    if save.OptionsListAccount[267] < Summoning("RooNextUpgReq", n, 0):
        break
    this._GenINFO[12] = n + 2
this._GenINFO.push(0)
this._GenINFO.push("躲身蹿蹲蹩蹦蹄蚀虚虔蘑终ひはねぬになとち")
this._GenINFO.push([])
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO[15].push(1)
this._GenINFO.push(-1)
this._GenINFO.push("Squid,Sequin,Nautilus,Koi,Angler,Leech,Aquaray,Jettison,Shoal,Eel,Marlin,Eclectic")
this._GenINFO.push("Unlocks_the_first_3_upgrades_in_the_Tar_Pit,_visit_through_top_left_corner|Boosts_all_of_Poppy's_Bonuses_by_1.5x_their_base_amount|Adds_two_more_Reset_Spirals_to_upgrade,_and_gives_+5_Pts_when_Fisheroo_Resetting|Boosts_all_of_Poppy's_Bonuses_by_2x_their_base_amount.|Unlocks_another_3_upgrades_in_the_Tar_Pit,_and_boosts_Tartar_Fish_gain_by_3x|The_Fishing_Buddy_upgrade_now_gives_+50%_Bluefin_caught_and_+50%_Shiny_Speed_per_Lv_past_Lv.5!|Boosts_all_of_Poppy's_Bonuses_by_2.5x_their_base_amount|Unlocks_the_final_2_upgrades_in_the_Tar_Pit,_and_boosts_Tartar_Fish_gain_by_another_3x|Boosts_all_of_Poppy's_Bonuses_by_3x_their_base_amount|Shiny_fishing_is_1%_faster_per_upgrade_LV_of_the_Tasty_Fishbait_upgrade|All_upgrades,_including_Tar_Pit_upgrades,_are_5%_cheaper_per_LV_of_King_Worm_upgrade|Poppy's_bonuses_are_now_{x_higher_than_they_were_at_first")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push("{x_bluefin_fish_caught|{x_shiny_fishing_speed_and_luck|All_upgrades_are_{x_cheaper|Other_Reset_bonuses_are_{x_higher|{x_Tartar_fish_caught")
this._GenINFO.push(800)
if Lv0_entry > 999 and save.OptionsListAccount[265] == 0:
    runLater(1000, this.actor):
        if save.CurrentMap == 0:
            save.DummyNumber5 = 0
            save.DummyText3 = "Hoot"
            createRecycledActor(
                getActorType(358), 896, 282, 0
            )
            runLater(200, this.actor):
                save.DummyNumber5 = 0
                save.DummyText3 = "Hoot"
                createRecycledActor(
                    getActorType(358), 858, 305, 0
                )
        if save.CurrentMap == 1:
            save.DummyNumber5 = 0
            save.DummyText3 = "Hoot"
            createRecycledActor(
                getActorType(358), 890, 252, 0
            )
            runLater(200, this.actor):
                save.DummyNumber5 = 0
                save.DummyText3 = "Hoot"
                createRecycledActor(
                    getActorType(358), 855, 280, 0
                )
        if save.CurrentMap == 2:
            save.DummyNumber5 = 0
            save.DummyText3 = "Hoot"
            createRecycledActor(
                getActorType(358), 813, 461, 0
            )
            runLater(200, this.actor):
                save.DummyNumber5 = 0
                save.DummyText3 = "Hoot"
                createRecycledActor(
                    getActorType(358), 855, 479, 0
                )
        if save.CurrentMap == 14:
            save.DummyNumber5 = 0
            save.DummyText3 = "Hoot"
            createRecycledActor(
                getActorType(358), 265, 685, 0
            )
            runLater(6000, this.actor):
                save.DummyText3 = "Hoot"
                createRecycledActor(
                    getActorType(358), 141, 763, 0
                )
            runLater(13000, this.actor):
                save.DummyText3 = "Hoot"
                createRecycledActor(
                    getActorType(358), 67, 860, 0
                )
        if save.CurrentMap == 17:
            save.DummyNumber5 = 0
            save.DummyText3 = "Hoot"
            createRecycledActor(
                getActorType(358), 393, 1, 0
            )
            runLater(200, this.actor):
                save.DummyText3 = "Hoot"
                createRecycledActor(
                    getActorType(358), 462, 12, 0
                )
            runLater(400, this.actor):
                save.DummyText3 = "Hoot"
                createRecycledActor(
                    getActorType(358), 400, 63, 0
                )
this._GenINFO.push([])
this._GenINFO[31].push(1)
this._GenINFO[31].push(2)
this._GenINFO[31].push(3)
this._GenINFO[31].push(4)
if len(FirebaseStorage.getServerVarLoadList("voteCategories")) > 0:
    this._GenINFO[31][0] = FirebaseStorage.getServerVarLoadList("voteCategories")[0]
if len(FirebaseStorage.getServerVarLoadList("voteCategories")) > 1:
    this._GenINFO[31][1] = FirebaseStorage.getServerVarLoadList("voteCategories")[1]
if len(FirebaseStorage.getServerVarLoadList("voteCategories")) > 2:
    this._GenINFO[31][2] = FirebaseStorage.getServerVarLoadList("voteCategories")[2]
if len(FirebaseStorage.getServerVarLoadList("voteCategories")) > 3:
    this._GenINFO[31][3] = FirebaseStorage.getServerVarLoadList("voteCategories")[3]
this._GenINFO.push(save.OptionsListAccount[308])
this._GenINFO.push(save.OptionsListAccount[308])
this._GenINFO.push([])
this._GenINFO[34].push(60)
this._GenINFO[34].push(30)
this._GenINFO[34].push(10)
if len(FirebaseStorage.getServerVarLoadList("votePercent")) > 0:
    this._GenINFO[34][0] = FirebaseStorage.getServerVarLoadList("votePercent")[0]
if len(FirebaseStorage.getServerVarLoadList("votePercent")) > 1:
    this._GenINFO[34][1] = FirebaseStorage.getServerVarLoadList("votePercent")[1]
if len(FirebaseStorage.getServerVarLoadList("votePercent")) > 2:
    this._GenINFO[34][2] = FirebaseStorage.getServerVarLoadList("votePercent")[2]
this._GenINFO.push(0)
runLater(600, this.actor):
    if not (save.CurrentMap != 50 and save.CurrentMap != 300):
        if save.OptionsListAccount[309] != floor((save.TimeAway.GlobalTime + this._GenINFO[37]) / 604800):
            save.OptionsListAccount[308] = 0
        if save.OptionsListAccount[451] != floor((save.TimeAway.GlobalTime + this._GenINFO[239]) / 604800):
            save.OptionsListAccount[450] = 0
this._GenINFO.push(this._GenINFO[31][0])
this._GenINFO.push(197860)
this._GenINFO.push("10 7 53 30 19 13 55 37 51 43 54 52".split(" "))
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("-1,-1")
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(3)
this._GenINFO.push(save.NONdummies[0])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._Score = 0
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
if save.CurrentMap == 216:
    this._TRIGGEREDtext = "d"
    this._customEvent_CavernStuffz()
    runLater(150, this.actor):
        this._TRIGGEREDtext = "d"
        this._customEvent_CavernStuffz()
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("")
this._GenINFO.push("")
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
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push("")
this._GenINFO.push("")
this._GenINFO.push(3)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(save.Holes[11][22])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push([])
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(3)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(1)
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
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(new StringMap())
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(3)
this._GenINFO.push(30)
this._GenINFO.push(30)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(max(0, save.OptionsListAccount[521]))
this._GenINFO.push(this._GenINFO[160])
this._GenINFO.push(0)
this._GenINFO.push(3)
this._GenINFO.push(20)
this._GenINFO.push(20)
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
this._GenINFO.push(new StringMap())
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[181].push(0)
this._GenINFO[181].push(0)
this._GenINFO[181].push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
runLater(500, this.actor) given t:
    if save.CurrentMap == 216:
        runPeriodically(100, this.actor):
            if this._GenINFO[190] == 1:
                this._GenINFO[189] += 0.1
    elif Thingies("SumStoneType", 0, 0) != -1:
        runPeriodically(100, this.actor):
            this._GenINFO[189] += 0.17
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
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(randomInt(0, 2))
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(4)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[216].push(0)
this._GenINFO[216].push(0)
this._GenINFO[216].push(0)
this._GenINFO.push([])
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
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[233].push(1)
this._GenINFO[233].push(2)
this._GenINFO[233].push(3)
this._GenINFO[233].push(4)
if len(FirebaseStorage.getServerVarLoadList("voteCat2")) > 0:
    this._GenINFO[233][0] = FirebaseStorage.getServerVarLoadList("voteCat2")[0]
if len(FirebaseStorage.getServerVarLoadList("voteCat2")) > 1:
    this._GenINFO[233][1] = FirebaseStorage.getServerVarLoadList("voteCat2")[1]
if len(FirebaseStorage.getServerVarLoadList("voteCat2")) > 2:
    this._GenINFO[233][2] = FirebaseStorage.getServerVarLoadList("voteCat2")[2]
if len(FirebaseStorage.getServerVarLoadList("voteCat2")) > 3:
    this._GenINFO[233][3] = FirebaseStorage.getServerVarLoadList("voteCat2")[3]
this._GenINFO.push(save.OptionsListAccount[450])
this._GenINFO.push(save.OptionsListAccount[450])
this._GenINFO.push([])
this._GenINFO[236].push(60)
this._GenINFO[236].push(30)
this._GenINFO[236].push(10)
if len(FirebaseStorage.getServerVarLoadList("votePercent2")) > 0:
    this._GenINFO[236][0] = FirebaseStorage.getServerVarLoadList("votePercent2")[0]
if len(FirebaseStorage.getServerVarLoadList("votePercent2")) > 1:
    this._GenINFO[236][1] = FirebaseStorage.getServerVarLoadList("votePercent2")[1]
if len(FirebaseStorage.getServerVarLoadList("votePercent2")) > 2:
    this._GenINFO[236][2] = FirebaseStorage.getServerVarLoadList("votePercent2")[2]
this._GenINFO.push(0)
this._GenINFO.push(this._GenINFO[233][0])
save.OptionsListAccount[453] = this._GenINFO[238]
this._GenINFO.push(543460)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push("1.318%,2.561%,8.992%,22.050%,32.918%,32.161%")
this._GenINFO.push(1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(4)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO[256].push(60)
this._GenINFO[256].push(0.0567)
this._GenINFO[256].push(0.541)
this._GenINFO[256].push(-1.202)
this._GenINFO[256].push(30)
this._GenINFO.push([])
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(null)
this._GenINFO.push(0)
this._GenINFO.push(str(RunCodeOfType("Event_SpectacularPetType")))
this._GenINFO.push(str(RunCodeOfType("Event_SpectacularPetCost")))
this._GenINFO.push(0)
this._GenINFO.push([])
this._GenINFO.push(0)
this._GenINFO.push(-1)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push(0)
this._GenINFO.push([])
this._UIinventory15 = []
this._UIinventory15On = []
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("PetTerritoryBar7.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("PetTerritoryBar6.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("VoteBon" + this._GenINFO[31][0] + ".png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("EventShopBuy0.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("BlackSquare.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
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
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("HoleUIbgB.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("LilBar.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LilBar.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LilBar.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LilBar.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LilBar.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LilBar.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LilBar.png"))
this._DL2.push(0)
this._DL1.push(addImgInst("LilBar.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("HoleUIbarG.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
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
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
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
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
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
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("VaultBut.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("NewPlayer.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
if "Tutorial" not in getCurrentSceneName()
    and "Colosseum" not in getCurrentSceneName()
    and "GrasslandsF" != getCurrentSceneName()
    and "boss" not in getCurrentSceneName().toLowerCase():
    if (Lv0_entry > 4 or len(save.GetPlayersUsernames) > 1)
        and save.KillsLeft2Advance[100][0] >= 1:
        save.OptionsListAccount[404] = 1
        GrowImgInstREAL(this._UIinventory15[61], 0, 0, 0, "OriginCentered")
        attachImageToActor(
            this._UIinventory15[61],
            save.OriginPixelActor[5], 9, 5, 1
        )
        this._UIinventory15On[61] = 1
        if len(save.GetPlayersUsernames) < 2 and Lv0_entry > 35:
            GrowImgInstREAL(this._UIinventory15[62], 0, 0, 0, "OriginCentered")
            attachImageToActor(
                this._UIinventory15[62],
                save.OriginPixelActor[5], 7, 80, 1
            )
            this._UIinventory15On[62] = 1
            if save.OptionsListAccount[341] == 0:
                save.OptionsListAccount[341] = 1
                if Language() >= 0:
                    this._UIinventory15[63] = addImgInst("NewCharReal"
                      + save.Number2Letter[floor(Language())]
                      + ".png")
                else:
                    this._UIinventory15[63] = addImgInst("NewCharReal.png")
                attachImageToHUD(this._UIinventory15[63], 147, 33)
                this._UIinventory15On[63] = 1
        elif ((Lv0_entry > 21 and Lv0_entry < 28 or Lv0_entry > 33 and Lv0_entry < FirebaseStorage.getServerVarLoad("GemD1_LvMAX")) and FirebaseStorage.isElectron() != 1 or (Lv0_entry > 27 and Lv0_entry < 31 or Lv0_entry > 34 and Lv0_entry < FirebaseStorage.getServerVarLoad("GemD1_LvMAX")) and FirebaseStorage.isElectron() == 1)
            and save.ServerGemsReceived < 5000
            and save.BundlesReceived.bon_w != 1
            and save.BundlesReceived.bon_x != 1
            and save.BundlesReceived.bon_y != 1:
            if Lv0_entry > 34
                and Lv0_entry < FirebaseStorage.getServerVarLoad("GemD1_LvMAX")
                and FirebaseStorage.isElectron() != 1
                or Lv0_entry > 34
                and Lv0_entry < FirebaseStorage.getServerVarLoad("GemD1_LvMAX")
                and FirebaseStorage.isElectron() == 1:
                this._UIinventory15[62] = addImgInst("NewPlayer3.png")
            else:
                this._UIinventory15[62] = addImgInst("NewPlayer2.png")
            GrowImgInstREAL(this._UIinventory15[62], 0, 0, 0, "OriginCentered")
            attachImageToActor(
                this._UIinventory15[62],
                save.OriginPixelActor[5], 7, 80, 1
            )
            this._UIinventory15On[62] = 2
            if save.OptionsListAccount[597] == 0:
                save.OptionsListAccount[597] = 1
                runLater(500, this.actor):
                    save.MenuType2 = 104
    elif save.OptionsListAccount[404] == 1:
        this._UIinventory15[61] = addImgInst("VaultMoveInfo.png")
        attachImageToActor(
            this._UIinventory15[61],
            save.OriginPixelActor[5], 9, 5, 1
        )
        this._UIinventory15On[61] = 2
this._DL1 = []
this._DL2 = []
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
if FirebaseStorage.getServerVarLoad("AprilFools") == 1:
    this._UIinventory15[70][0] = addImgInst("HoleJusticePpl0.png")
    this._UIinventory15[70].push(addImgInst("AprilFool.png"))
    this._UIinventory15On[70].push(0)
    this._UIinventory15[70].push(addImgInst("AprilFoolb.png"))
    this._UIinventory15On[70].push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("MeritBon" + this._GenINFO[233][0] + ".png"))
this._UIinventory15On.push(0)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._DL1.push(addImgInst("Blank.png"))
this._DL2.push(0)
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
this._DL1 = []
this._DL2 = []
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._UIinventory15.push(addImgInst("Blank.png"))
this._UIinventory15On.push(0)
if "Tutorial" not in getCurrentSceneName()
    and "Colosseum" not in getCurrentSceneName()
    and "GrasslandsF" != getCurrentSceneName()
    and "boss" not in getCurrentSceneName().toLowerCase()
    and (Lv0_entry > 4 or len(save.GetPlayersUsernames) > 1):
    GrowImgInstREAL(this._UIinventory15[70][0], 0, 0, 0, "OriginCentered")
    attachImageToActor(
        this._UIinventory15[70][0],
        save.OriginPixelActor[5], 12, 142, 1
    )
    GrowImgInstREAL(this._UIinventory15[70][0], -200, 200, 0.01, "none")
    this._UIinventory15On[70][0] = 1
this._DL1 = []
this._DL2 = []
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this._DL1 = []
this._DL2 = []
this._UIinventory15.push(this._DL1)
this._UIinventory15On.push(this._DL2)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_OwlEvent)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_2)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_3)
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
runPeriodically(
    1000,
    v(this, this._event_Every1sec), this.actor
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_GrimoireVault)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Events)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_7)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Kangaroo)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_8)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Hole)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_9)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_10)
)
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_11)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_caverns03)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_cavern45)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_caverns617)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_monumentgameplay)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_villagers)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_12)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_13)
)
```

**Uses:** `GrowImgInstREAL`, `Holes`, `Holes2`, `Language`, `RunCodeOfType`, `Summoning`, `Thingies`, `_customEvent_CavernStuffz`, `addImgInst`, `addListener`, `anchorToScreen`, `doOnUpdate`, `indexOf`, `push`, `split`, `toLowerCase`, `tween`, `v`  
**Reads:** `BundlesReceived`, `CurrentMap`, `CustomLists`, `DummyNumber5`, `DummyText3`, `GetPlayersUsernames`, `Holes`, `KillsLeft2Advance`, `Lv0`, `MenuType2`, `NONdummies`, `Number2Letter`, `OptionsListAccount`, `OriginPixelActor`, `PixelHelperActor`, `ServerGemsReceived`, `TimeAway`, `UserInfo`  
