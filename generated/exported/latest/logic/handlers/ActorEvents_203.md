# ActorEvents_203

2 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_customEvent_AFKclaim](#_customevent_afkclaim)
- [init](#init)

---

### _customEvent_AFKclaim

**Tables:** `HolesInfo[41][*]`, `StarQuests`, `StarQuests[*][0]`, `StarQuests[*][8]`, `TalentOrder[*]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this._ClaimedStatus == 0:
    runLater(60, this.actor) given t:
        Script.engine.EveryScene._GenInfoALL[5] = 1
        for s in range(len(this._GainsDisplayList)):
            if randomInt(0, 100) < min(90, cache.DNSM.AlchBubbles.DubEXP + GetBribeBonus("7" = Double Exp Scheme) + (GuildBonuses(15 = Craps) + min(CardBonus(47 = +{% Double AFK claim chance), 20) + (cache.DNSM.BoxRewards["14a"] + 15 * GamingStatType("SuperBitType", 10, 0)))):
                save.DummyNumber4 = 2
            else:
                save.DummyNumber4 = 1
            if "Main_Exp" == this._GainsDisplayList[s][0]:
                this._DummyExpType = 0
            elif "Mining_Exp" == this._GainsDisplayList[s][0]:
                this._DummyExpType = 1
            elif "Smithing_Exp" == this._GainsDisplayList[s][0]:
                this._DummyExpType = 2
            elif "Choppin_Exp" == this._GainsDisplayList[s][0]:
                this._DummyExpType = 3
            elif "Fishing_Exp" == this._GainsDisplayList[s][0]:
                this._DummyExpType = 4
            elif "Catching_Exp" == this._GainsDisplayList[s][0]:
                this._DummyExpType = 6
            elif "Cooking_Exp" == this._GainsDisplayList[s][0]:
                this._DummyExpType = 10
            elif "Laboratory_Exp" == this._GainsDisplayList[s][0]:
                this._DummyExpType = 12
            elif "Divinity_Exp" == this._GainsDisplayList[s][0]:
                this._DummyExpType = 14
            elif "Spelunking_Exp" == this._GainsDisplayList[s][0]:
                this._DummyExpType = 19
            elif "Kills" == this._GainsDisplayList[s][0]
                and (getValueForScene(save.SceneEvents_n, "_DefaultExpType") == 0 or getValueForScene(save.SceneEvents_n, "_DefaultExpType") == 7):
                killmonsterQuest(
                    save.AFKtarget, this._GainsDisplayList[s][1]
                )
                AFKcode(
                    "Forge", this._GainsDisplayList[s][1]
                    * (Talent(1, 280 = SMELTIN' ERRYDAY) / 100)
                    * Talent(2, 280 = SMELTIN' ERRYDAY)
                )
                this._DummyRepeatIndex = s
                for index in range(len(save.KillsLeft2Advance[floor(save.CurrentMap)])):
                    save.KillsLeft2Advance[floor(save.CurrentMap)][index] -= this._GainsDisplayList[floor(this._DummyRepeatIndex)][1]
                if save.CurrentMap == 166:
                    ActionBlock("RiftTaskProgress", "add", 1, this._GainsDisplayList[floor(this._DummyRepeatIndex)][1])
                    ActionBlock("RiftTaskProgress", "add", 10, this._GainsDisplayList[floor(this._DummyRepeatIndex)][1])
                    ActionBlock("RiftTaskProgress", "add", 11, this._GainsDisplayList[floor(this._DummyRepeatIndex)][1])
            if "_Exp" in str(this._GainsDisplayList[s][0])
                and this._GainsDisplayList[s][1] > 0:
                giveEXP(
                    this._DummyExpType, this._GainsDisplayList[s][1]
                    * save.DummyNumber4
                )
                if this._DummyExpType == 14
                    and save.Divinity[save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 3:
                    r = save.PlayerDATABASE
                    r = keys(r)
                    temp = len(r)
                    o = 0
                    while o < temp:
                        u = r[o++]
                        if save.UserInfo[0] != u:
                            save.PlayerDATABASE[str(u)].Exp0[14] += Divinity("DivPerHr_EXP", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0)
                              * floor(this._AwayTime / 3600)
                if save.DummyNumber4 == 2:
                    save.PopupType = 133
                    save.DummyNumber = this._DummyExpType
                    createRecycledActor(
                        getActorType(40), 480, 240, 0
                    )
            if "Divinity_PTS" == this._GainsDisplayList[s][0]:
                save.Divinity[24] += this._GainsDisplayList[s][1]
        if save.Divinity[save.GetPlayersUsernames.indexOf(save.UserInfo[0])] == 5
            and save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0:
            giveEXP(
                14,
                Divinity("DivPerHr_EXP", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 0)
                  * floor(this._AwayTime / 3600)
            )
        for s in range(len(this._ItemsToDROP)):
            if "_Card" not in str(this._ItemsToDROP[s][0])
                and "SmithingRecipes" not in str(this._ItemsToDROP[s][0])
                and "TalentBook" not in str(this._ItemsToDROP[s][0])
                and this._ItemsToDROP[s][1] > 50:
                this._DummyList = []
                this._DummyList.push(this._ItemsToDROP[s][0])
                this._DummyList.push(floor(this._ItemsToDROP[s][1] / 2))
                this._ItemsToDROP.push(this._DummyList)
                this._ItemsToDROP[s][1] -= floor(this._ItemsToDROP[s][1] / 2)
        for s in range(len(this._ItemsToDROP)):
            save.DummyNumber = -1
            save.dummyDisplayPopup = str(this._ItemsToDROP[s][0])
            r = this._ItemsToDROP[s][1]
            save.DummyNumber = r
            if "SmithingRecipes" in save.dummyDisplayPopup:
                save.DummyNumber2 = save.DummyNumber
                r = Engine.engine
                save.DummyNumber = StringTools.replace(save.dummyDisplayPopup, "SmithingRecipes", "")
            elif "TalentBook" in save.dummyDisplayPopup:
                save.DummyNumber2 = str(save.DummyNumber).substring(floor(str(save.DummyNumber).charAt(0)
                  + 1), len(str(save.DummyNumber))
                  + 1)
                r = Engine.engine
                save.DummyNumber = CustomLists.TalentOrder[floor(str(save.DummyNumber).substring(1, floor(str(save.DummyNumber).charAt(0)
                  + 1)))]
            save.dummyActor = []
            save.dummyActor.push(s)
            save.dummyActor.push(len(this._ItemsToDROP) - 1)
            r = save.dummyActor
            o = save.OtherPlayers
            r.push(o[UserInfo_entry].ActorEvents_20._PlayerNode)
            save.dummyActor.push(0)
            save.DummyText3 = "ItemDropFromAFKgainClickZZZ"
            s = getActorType(44)
            temp = save.OtherPlayers
            temp = temp[UserInfo_entry].getX() - -36
            r = save.NodeY
            o = save.OtherPlayers
            createRecycledActor(s, temp, r[floor(o[UserInfo_entry].ActorEvents_20._PlayerNode)]
              - 36, 0)
            save.DummyText3 = "nahh"
        save.OptionsList[18] = 0
        if save.UserInfo[0] == save.GetPlayersUsernames[0] and save.Lv0[0] < 8:
            save.DummyText = "TT1"
            createRecycledActor(
                getActorType(209), 0, 0, 0
            )
        TaskProgress(0, 2, "add", this._AwayTime / 3600)
        steamachieve(46, this._AwayTime / 3600)
        steamachieve(47, this._AwayTime / 3600)
        steamachieve(48, this._AwayTime / 3600)
        steamachieve(49, this._AwayTime / 3600)
        if "GrasslandsA" == getCurrentSceneName()
            and save.QuestComplete.Stiltzcho4 == 0:
            save.QuestStatus.Stiltzcho4[0] += floor(this._AwayTime)
        elif "GrasslandsB" == getCurrentSceneName()
            and save.QuestComplete.Stiltzcho5 == 0:
            save.QuestStatus.Stiltzcho5[0] += floor(this._AwayTime)
        elif "JungleA" == getCurrentSceneName() and save.QuestComplete.Stiltzcho6 == 0:
            save.QuestStatus.Stiltzcho6[0] += floor(this._AwayTime)
        if "ySnowA3" == getCurrentSceneName() and save.QuestComplete.Yondergreen5 == 0:
            if this._AwayTime >= 14820 and this._AwayTime <= 15180:
                save.QuestStatus.Yondergreen5[0] = 1
        elif "ySnowA2" == getCurrentSceneName()
            and save.QuestComplete.Yondergreen6 == 0:
            if this._AwayTime >= 34200 and this._AwayTime <= 34560:
                save.QuestStatus.Yondergreen6[0] = 1
        elif "ySnowC3" == getCurrentSceneName()
            and save.QuestComplete.Yondergreen7 == 0
            and this._AwayTime >= 78480
            and this._AwayTime <= 78840:
            save.QuestStatus.Yondergreen7[0] = 1
        for s in range(len(CustomLists.StarQuests)):
            if str(save.CurrentMap) == CustomLists.StarQuests[s][0]:
                if CustomLists.StarQuests[s][8] == 3:
                    ProgressStarsign(s, this._AwayTime / 3600)
                break
        if Talent(1, 371 = I DREAM OF PEACE AND EGG) > 0
            and round(this._AwayTime) % 3600 > 5:
            save.OptionsListAccount[87] += 3
                * Breeding("TotalTimeForEgg", "0", 0, 0)
                * (Talent(1, 371 = I DREAM OF PEACE AND EGG) / 100)
                  * min(10, floor(this._AwayTime / 36000))
        if this._AwayTime / 3600 > 4.9:
            TaskProgress(0, 4, "Guild", 1)
        if this._AwayTime / 3600 > 0.99
            and Talent(1, 651 = SPICE SPILLAGE) > 100 * randomFloat():
            save.PixelHelperActor[22].ActorEvents_548._TRIGGEREDtext = "zQQQ"
            save.PixelHelperActor[22].shout("_customEvent_PetUpg")
        o = save.MonsterDefinitionsGET
        if "COOKING" == o[save.AFKtarget].AFKtype:
            if save.QuestComplete.Gobo4 == 0:
                save.QuestStatus.Gobo4[2] += ceil(this._AwayTime / 60)
        else:
            o = save.MonsterDefinitionsGET
            if "LABORATORY" == o[save.AFKtarget].AFKtype:
                Reg_ach_add_status(215, this._AwayTime / 3600)
        if this._AwayTime / 3600 >= 7.9
            and randomFloatBetween(0, 100) < cache.DNSM.StarSigns.TimeCandy:
            save.DummyNumber = randomFloatBetween(0, 100)
            if save.DummyNumber < 0.5:
                save.DummyText = "Timecandy4"
            elif save.DummyNumber < 3:
                save.DummyText = "Timecandy3"
            elif save.DummyNumber < 20:
                save.DummyText = "Timecandy2"
            else:
                save.DummyText = "Timecandy1"
            r = save.DummyText
            o = save.OtherPlayers
            s = o[UserInfo_entry].ActorEvents_20._PlayerNode
            o = save.OtherPlayers
            temp = o[UserInfo_entry].getXCenter() - 16
            o = save.OtherPlayers
            DropSomething(r, 1, 0, 0, 0, s, 0, temp, o[UserInfo_entry].ActorEvents_20._PlayerNode)
        t = 0
        while t < 2:
            s = t
            t += 1
            if s == 0
                and this._AwayTime / 3600 >= 29.8
                and randomFloatBetween(0, 100) < Talent(1, 633 = MILKYWAY CANDIES)
                or s == 1
                and this._AwayTime / 3600 >= 39.8
                and randomFloatBetween(0, 100) < cache.DNSM.StarSigns.TC40p:
                if s == 1:
                    temp = Engine.engine
                    save.DummyNumber = randomFloatBetween(0, 100)
                    if save.DummyNumber < 18:
                        save.DummyText = "Timecandy4"
                    elif save.DummyNumber < 40:
                        save.DummyText = "Timecandy3"
                    else:
                        save.DummyText = "Timecandy2"
                else:
                    if this._AwayTime / 3600 >= 150:
                        save.DummyNumber = 4
                        if randomFloatBetween(0, 100) < min(50, this._AwayTime / 3600 - 150):
                            r = Engine.engine
                            save.DummyNumber = 1 + save.DummyNumber
                    elif this._AwayTime / 3600 >= 100:
                        save.DummyNumber = 3
                        if randomFloatBetween(0, 100) < this._AwayTime / 3600 - 100:
                            r = Engine.engine
                            save.DummyNumber = 1 + save.DummyNumber
                    elif this._AwayTime / 3600 >= 60:
                        save.DummyNumber = 2
                        if randomFloatBetween(0, 80) < this._AwayTime / 3600 - 60:
                            r = Engine.engine
                            save.DummyNumber = 1 + save.DummyNumber
                    else:
                        save.DummyNumber = 1
                        if randomFloatBetween(0, 60) < this._AwayTime / 3600 - 30:
                            r = Engine.engine
                            save.DummyNumber = 1 + save.DummyNumber
                    r = Engine.engine
                    save.DummyText = "Timecandy" + save.DummyNumber
                r = save.DummyText
                o = save.OtherPlayers
                s = o[UserInfo_entry].ActorEvents_20._PlayerNode
                temp = save.OtherPlayers
                temp = temp[UserInfo_entry].getXCenter() - 16
                o = save.OtherPlayers
                DropSomething(r, 1, 0, 0, 0, s, 0, temp, o[UserInfo_entry].ActorEvents_20._PlayerNode)
        for s in range(len(save.ShrineInfo)):
            if save.ShrineInfo[s][3] > 0.7
                and (save.CurrentMap == save.ShrineInfo[s][0] or Thingies("LegendPTS_bonus", 38, 0) >= 1 or MainframeBonus(5) == 1 and floor(save.CurrentMap / 50) == floor(save.ShrineInfo[s][0] / 50)):
                save.ShrineInfo[s][4] += this._AwayTime
                  * WorkbenchStuff("ShrineExpBonus", s, 0)
                  / 3600
                while save.ShrineInfo[s][4] >= WorkbenchStuff("ShrineHrREQ", save.ShrineInfo[s][3], 0):
                    save.ShrineInfo[s][4] -= WorkbenchStuff("ShrineHrREQ", save.ShrineInfo[s][3], 0)
                    save.ShrineInfo[s][3] += 1
        if this._AwayTime / 3600 >= 168:
            Reg_ach_add_status(80, 1)
        save.PixelHelperActor[23].ActorEvents_577._GenINFO[84] = 1
        if save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0:
            if cache.DNSM.BoxRewards["21a"] > 0:
                save.PixelHelperActor[23].ActorEvents_577._GenINFO[34] = min(0.2, cache.DNSM.BoxRewards["21a"]
                  / 100) * this._AwayTime
            if cache.DNSM.BoxRewards["23a"] > 0:
                save.PixelHelperActor[23].ActorEvents_577._GenINFO[37] = min(0.2, cache.DNSM.BoxRewards["23a"]
                  / 100) * this._AwayTime
            if randomFloat() < (GoldFoodBonuses("SailAFKz") + cache.DNSM.AlchBubbles.A3ACTIVE) / 100:
                save.PixelHelperActor[23].ActorEvents_577._GenINFO[34] = this._AwayTime
                  + save.PixelHelperActor[23].ActorEvents_577._GenINFO[34]
                save.DummyText = "etcPixelDropLol"
                save.dummyDamageDealt = 0
                save.dummyDisplayPopup = if this._AwayTime < 3600 then ceil(this._AwayTime
                  / 60) + "minute_progress_for_sailing" else floor(this._AwayTime
                  / 3600) + "hr_progress_for_sailing"
                save.dummyDisplayEXPTYPE = "Null"
                createRecycledActor(
                    getActorType(34), 8, 457, 2
                )
                save.dummyDisplayEXPTYPE = "Null"
            if randomFloat() < (GoldFoodBonuses("GamerAFKz") + cache.DNSM.AlchBubbles.W3ACTIVE + Talent(1, 175 = UNDYING PASSION)) / 100:
                save.PixelHelperActor[23].ActorEvents_577._GenINFO[37] = this._AwayTime
                  + save.PixelHelperActor[23].ActorEvents_577._GenINFO[37]
                save.DummyText = "etcPixelDropLol"
                save.dummyDamageDealt = 0
                save.dummyDisplayPopup = if this._AwayTime < 3600 then ceil(this._AwayTime
                  / 60) + "minute_progress_for_gaming" else floor(this._AwayTime
                  / 3600) + "hr_progress_for_gaming"
                save.dummyDisplayEXPTYPE = "Null"
                createRecycledActor(
                    getActorType(34), 8, 457, 2
                )
                save.dummyDisplayEXPTYPE = "Null"
        if Divinity("Bonus_MAJOR", save.GetPlayersUsernames.indexOf(save.UserInfo[0]), 4) == 1
            and save.PixelHelperActor[23].ActorEvents_577._GenINFO[86] == 0:
            save.DummyText = "etcPixelDropLol"
            save.dummyDamageDealt = 0
            if randomInt(1, 6) == 1:
                save.dummyDisplayPopup = "refinery"
                for index2 in range(round(1 + floor(save.Refinery[0][0] / 3))):
                    save.Refinery[0][index2 + 1] += this._AwayTime
            elif randomInt(1, 5) == 1:
                save.dummyDisplayPopup = "3d_printer"
                o = save.TimeAway
                o.Printer = save.TimeAway.Printer - this._AwayTime
            elif randomInt(1, 4) == 1:
                save.dummyDisplayPopup = "cooking"
                save.PixelHelperActor[21].ActorEvents_510._GenINFO[70] += this._AwayTime
            elif randomInt(1, 3) == 1:
                save.dummyDisplayPopup = "pet_breeding"
                save.OptionsListAccount[87] += this._AwayTime
            elif randomInt(1, 2) == 1:
                save.dummyDisplayPopup = "sailing"
                save.PixelHelperActor[23].ActorEvents_577._GenINFO[34] += this._AwayTime
            else:
                save.dummyDisplayPopup = "gaming_garden"
                save.PixelHelperActor[23].ActorEvents_577._GenINFO[37] += this._AwayTime
            if this._AwayTime < 3600:
                r = ceil(this._AwayTime / 60)
                  + "minute_progress_for_" + save.dummyDisplayPopup
            else:
                r = floor(this._AwayTime / 3600)
                  + "hr_progress_for_" + save.dummyDisplayPopup
            save.dummyDisplayPopup = r
            save.dummyDisplayEXPTYPE = "Null"
            createRecycledActor(
                getActorType(34), 8, 457, 2
            )
            save.dummyDisplayEXPTYPE = "Null"
        if len(this._GainsDisplayList) > 0.5:
            if "Nothing_Hrs" == this._GainsDisplayList[0][0]
                and floor(this._AwayTime / 3600) > 0:
                save.OptionsListAccount[184] += floor(this._AwayTime / 3600)
                save.DummyText = "etcPixelDropLol"
                save.dummyDamageDealt = 0
                save.dummyDisplayPopup = floor(this._AwayTime / 3600)
                  + "hr_of_nothing_afk"
                save.dummyDisplayEXPTYPE = "Null"
                createRecycledActor(
                    getActorType(34), 8, 457, 2
                )
                save.dummyDisplayEXPTYPE = "Null"
            if "Monument_Hrs" == this._GainsDisplayList[0][0]
                and floor(this._AwayTime / 3600) > 0:
                save.dummyDamageDealt = ["3", "9", "12", "18"].indexOf(str(save.Holes[0][save.GetPlayersUsernames.indexOf(save.UserInfo[0])]))
                if save.dummyDamageDealt >= 0:
                    save.Holes[14][round(2 * save.dummyDamageDealt)] += max(0, floor(this._GainsDisplayList[0][1]))
                    save.DummyText = "etcPixelDropLol"
                    save.dummyDisplayPopup = max(0, floor(this._GainsDisplayList[0][1]))
                      + ("hr_of_" + CustomLists.HolesInfo[41][floor(save.dummyDamageDealt)]
                      + "_respect")
                    save.dummyDamageDealt = 0
                    save.dummyDisplayEXPTYPE = "Null"
                    createRecycledActor(
                        getActorType(34), 8, 457, 2
                    )
                    save.dummyDisplayEXPTYPE = "Null"
        Script.engine.EveryScene._GenInfoALL[4] = 0
        save.PixelHelperActor[6].shout("_customEvent_savelocal10sec")
        save.OptionsList[18] = 0
        recycleActor(this.actor)
this._ClaimedStatus = 1
```

**Uses:** `AFKcode`, `ActionBlock`, `Breeding`, `CardBonus`, `Divinity`, `DropSomething`, `GamingStatType`, `GetBribeBonus`, `GoldFoodBonuses`, `GuildBonuses`, `MainframeBonus`, `ProgressStarsign`, `Reg_ach_add_status`, `Talent`, `TaskProgress`, `Thingies`, `WorkbenchStuff`, `charAt`, `getX`, `getXCenter`, `giveEXP`, `indexOf`, `killmonsterQuest`, `push`, `shout`, `steamachieve`, `substring`  
**Reads:** `AFKtarget`, `CurrentMap`, `CustomLists`, `DNSM`, `Divinity`, `DummyNumber`, `DummyNumber2`, `DummyNumber4`, `DummyText`, `DummyText3`, `GetPlayersUsernames`, `Holes`, `KillsLeft2Advance`, `Lv0`, `MonsterDefinitionsGET`, `NodeY`, `OptionsList`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerDATABASE`, `PopupType`, `QuestComplete`, `QuestStatus`, `Refinery`, `SceneEvents_n`, `ShrineInfo`, `TimeAway`, `UserInfo`, `dummyActor`, `dummyDamageDealt`, `dummyDisplayEXPTYPE`, `dummyDisplayPopup`  

### init

**Tables:** `NonAFKmonsters`

```python
this._isThisAutoClaimed = 0
this._SpliceHappened = 0
this._ClaimedStatus = 0
this._MouseDownY = 0
this._MouseDown = 0
this._SpliceStatus = 0
this._RerollStatus = 0
if save.OptionsListAccount[527] == 1:
    this._isThisAutoClaimed = 1
if min(pow(Talent(1, 27 = REROLL PLS) + GuildBonuses(15 = Craps), 0.9), 40) > randomFloatBetween(0.05, 100):
    this._DN = 1
    t = cache.DNSM
    if cache.DNSM.AFKfoodConsumeWARNING is set
        and len(cache.DNSM.AFKfoodConsumeWARNING) > 1:
        this._AwayGainFoodMulti = cache.DNSM.AFKfoodConsumeWARNING[0]
            / (cache.DNSM.AFKfoodConsumeWARNING[1] + 0.01)
        if this._AwayGainFoodMulti > 1.2:
            this._DN = 0
    if this._DN == 1:
        runLater(20, this.actor):
            this._RerollStatus = 1
            this._RerollImg = addImgInst("AFKreroll.png")
            if this._isThisAutoClaimed == 0:
                attachImageToActor(this._RerollImg, this.actor, -54, 10, 1)
for s in range(len(save.BuffsActive)):
    if save.BuffsActive[s][0] == 45:
        save.BuffsActive[s][1] = 1
t = save.ItemDefinitionsGET
r = str(save.EquipmentOrder[1][6])
if t[r].ID > floor(save.CurrentMap / 50):
    t = save.MonsterDefinitionsGET
    if "FIGHTING" == t[save.AFKtarget].AFKtype:
        runLater(30, this.actor):
            this._SpliceStatus = 1
            this._SpliceImg = addImgInst("AFKsplice.png")
            if this._isThisAutoClaimed == 0:
                if this._RerollStatus == 1:
                    attachImageToActor(this._SpliceImg, this.actor, -54, 70, 1)
                else:
                    attachImageToActor(this._SpliceImg, this.actor, -54, 10, 1)
if save.PixelHelperActor[7].ActorEvents_340._GenINFO[11] == 2:
    save.PixelHelperActor[7].ActorEvents_340._GenINFO[18] = 1
this._EnableDOUBLER = 0
save.MenuType = 0
save.MenuType2 = 0
save.PixelHelperActor[7].ActorEvents_340._GenINFO[6] = -1
save.PixelHelperActor[7].ActorEvents_340._GenINFO[25] = -1
save.PixelHelperActor[7].ActorEvents_340._GenINFO[28] = -1
save.PixelHelperActor[8].ActorEvents_481._GenINFO[90] = -1
save.PixelHelperActor[8].ActorEvents_481._GenINFO[92] = -1
if save.PixelHelperActor[8].ActorEvents_481._GenINFO[91] != -1:
    save.PixelHelperActor[8].ActorEvents_481._TRIGGEREDtext = "a"
    save.PixelHelperActor[8].shout("_customEvent_RiftStuff")
if "zFishingD" == getCurrentSceneName():
    save.PixelHelperActor[24].ActorEvents_623._TRIGGEREDtext = "bdkm"
    save.PixelHelperActor[24].shout("_customEvent_IslandStuff")
if save.PixelHelperActor[24].ActorEvents_623._GenINFO[9] == 1:
    save.PixelHelperActor[24].ActorEvents_623._TRIGGEREDtext = "j"
    save.PixelHelperActor[24].shout("_customEvent_IslandStuff")
clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton1"))
clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton2"))
clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton3"))
clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton4"))
clearFiltersForImage(save.PixelHelperActor[0].getValue("ActorEvents_29", "_UIbutton5"))
if save.OptionsList[18] == 1:
    recycleActor(save.PixelHelperActor[17])
this.actor.anchorToScreen()
save.OptionsList[18] = 1
save.PixelHelperActor[17] = this.actor
this._DoubleAvailable = 1
this._AllItems = save.DummyMap
this._ItemsToDROP = []
this._DummyList = []
if "COIN" in this._AllItems:
    this._DummyList.push("COIN")
    this._DummyList.push(this._AllItems.COIN)
    this._ItemsToDROP.push(this._DummyList)
this._GainsDisplayList = []
this._AwayTime = this._AllItems.Time
s = this._AllItems
if "Time" in s:
    deletes.Time
this._SpecialKeys = []
this._SpecialKeys2 = []
this._SpecialKeys.push("Kills")
this._SpecialKeys.push("COIN")
this._SpecialKeys.push("Main_Exp")
this._SpecialKeys.push("Mining_Exp")
this._SpecialKeys.push("Smithing_Exp")
this._SpecialKeys.push("Choppin_Exp")
this._SpecialKeys.push("Fishing_Exp")
this._SpecialKeys.push("Catching_Exp")
this._SpecialKeys.push("Cooking_Exp")
this._SpecialKeys.push("Laboratory_Exp")
this._SpecialKeys.push("Divinity_Exp")
this._SpecialKeys.push("Spelunking_Exp")
this._SpecialKeys.push("Nothing_Hrs")
t = len(this._SpecialKeys)
for s in range(t):
    if str(this._SpecialKeys[s]) in this._AllItems:
        this._DummyList = []
        if "COIN" == this._SpecialKeys[s]:
            this._DummyList.push("Coins")
        else:
            this._DummyList.push(str(this._SpecialKeys[s]))
        this._DummyList.push(str(this._AllItems[str(this._SpecialKeys[s])]))
        this._GainsDisplayList.push(this._DummyList)
        r = str(this._SpecialKeys[s])
        if r in this._AllItems:
            deletes[r]
if "Divinity_PTS" in this._AllItems:
    this._DummyList = []
    this._DummyList.push("Divinity_PTS")
    this._DummyList.push(str(this._AllItems.Divinity_PTS))
    this._GainsDisplayList.push(this._DummyList)
    if "Divinity_PTS" in this._AllItems:
        deletes.Divinity_PTS
if "Nothing_Hrs" in this._AllItems:
    this._DummyList = []
    this._DummyList.push("Nothing_Hrs")
    this._DummyList.push(str(this._AllItems.Nothing_Hrs))
    this._GainsDisplayList.push(this._DummyList)
    if "Nothing_Hrs" in this._AllItems:
        deletes.Nothing_Hrs
if "Monument_Hrs" in this._AllItems:
    this._DummyList = []
    this._DummyList.push("Monument_Hrs")
    this._DummyList.push(str(this._AllItems.Monument_Hrs))
    this._GainsDisplayList.push(this._DummyList)
    if "Monument_Hrs" in this._AllItems:
        deletes.Monument_Hrs
if RunCodeOfTypeXforThingY("OverkillStuffs", "3") == 1
    and save.AFKtarget not in CustomLists.NonAFKmonsters
    and len(save.MapMonstersList) != 0:
    t = save.MonsterDefinitionsGET
    r = save.AFKtarget
    if "FIGHTING" == t[r].AFKtype:
        for index in range(4):
            t = CustomMaps.MonsterDrops
            r = save.AFKtarget
            if "N/A" == t[r][index][3]:
                temp = CustomMaps.MonsterDrops
                m = "COIN" != temp[save.AFKtarget][index][0]
            else:
                m = false
            if m:
                r = CustomMaps.MonsterDrops
                u = "Cards" not in str(r[save.AFKtarget][index][0])
            else:
                u = false
            if u:
                r = cache.DNSM
                u = CustomMaps.MonsterDrops
                r["3dSamplDT"] = u[save.AFKtarget][index][0]
                break
        t = this._AllItems
        r = str(cache.DNSM["3dSamplDT"])
        if r in t:
            t = this._AllItems
            r = str(cache.DNSM["3dSamplDT"])
            temp = this._AllItems
            u = floor(
                temp[str(cache.DNSM["3dSamplDT"])]
                * max(1, 1 + WorkbenchStuff("MultiKillTOTAL", -1, 0) / 100)
            )
            t[r] = u
s = keys(this._AllItems)
i = len(s)
m = 0
while m < i:
    g = s[m++]
    if this._AllItems[str(g)] < -10:
        this._AllItems[str(g)] = 1000000000
r = this._AllItems
s = keys(r)
i = len(s)
m = 0
while m < i:
    g = s[m++]
    if "%_Chance_for_a_Card" != g:
        this._DummyList = []
        if "Cards" == str(g).substring(0, 5):
            t = save.MonsterDefinitionsGET
            if str(save.ItemDefinitionsGET[str(g)].desc_line1) in save.MonsterDefinitionsGET:
                u = this._DummyList
                temp = save.MonsterDefinitionsGET
                u.push(temp[str(save.ItemDefinitionsGET[str(g)].desc_line1)].Name
                  + "_Card")
            else:
                this._DummyList.push(save.ItemDefinitionsGET[str(g)].desc_line2
                  + "_Card")
        else:
            this._DummyList.push(StringTools.replace(str(save.ItemDefinitionsGET[str(g)].displayName), "|", "temp"))
        if "Cards" == str(g).substring(0, 5):
            r = save.Cards[0]
            if r[str(save.ItemDefinitionsGET[str(g)].desc_line1)] == 0:
                this._DummyList.push(1)
            else:
                this._DummyList.push(str(this._AllItems[str(g)]))
        elif "Obol" in str(g):
            this._DummyList.push(1)
        else:
            this._DummyList.push(str(this._AllItems[str(g)]))
        this._GainsDisplayList.push(this._DummyList)
        this._DummyList = []
        this._DummyList.push(g)
        if "Cards" == str(g).substring(0, 5):
            r = save.Cards[0]
            if r[str(save.ItemDefinitionsGET[str(g)].desc_line1)] == 0:
                this._DummyList.push(1)
            else:
                this._DummyList.push(this._AllItems[str(g)])
        elif "Obol" in str(g):
            this._DummyList.push(1)
        else:
            this._DummyList.push(this._AllItems[str(g)])
        this._ItemsToDROP.push(this._DummyList)
t = CustomMaps.MonsterDrops
if save.AFKtarget in CustomMaps.MonsterDrops:
    this._DN = 0
    u = this._AwayTime / 3600
    m = TotalStats("Drop_Rarity")
        * HourlyKillRate("Fighting")
        * AFKgainrates("Fighting")
        * (HourlyKillRate("SurvivabilityPCT") / 100)
    t = CustomMaps.MonsterDrops
    s = t[save.AFKtarget][0][1]
    t = CustomMaps.MonsterDrops
    this._DN = u * m * s
        * t[save.AFKtarget][0][2]
        * ArbitraryCode("MonsterCash")
    if this._DN > 100000000:
        for s in range(len(this._ItemsToDROP)):
            if "COIN" == this._ItemsToDROP[s][0]:
                this._ItemsToDROP[s][1] = this._DN + 0.1
        for s in range(len(this._GainsDisplayList)):
            if "Coins" == this._GainsDisplayList[s][0]:
                this._GainsDisplayList[s][1] = this._DN + 0.1
if this._AwayTime > 129240:
    for s in range(len(this._ItemsToDROP)):
        if "_Exp" in str(this._ItemsToDROP[s][0])
            and cache.DNSM.BoxRewards["14b"] > 0.1:
            this._ItemsToDROP[s][1] *= (1 + cache.DNSM.BoxRewards["14b"] / 100)
        elif "COIN" == this._ItemsToDROP[s][0] and cache.DNSM.BoxRewards["14c"] > 0.1:
            this._ItemsToDROP[s][1] *= (1 + cache.DNSM.BoxRewards["14c"] / 100)
    for s in range(len(this._GainsDisplayList)):
        if "_Exp" in str(this._GainsDisplayList[s][0])
            and cache.DNSM.BoxRewards["14b"] > 0.1:
            this._GainsDisplayList[s][1] *= (1 + cache.DNSM.BoxRewards["14b"] / 100)
        elif "Coins" == this._GainsDisplayList[s][0]
            and cache.DNSM.BoxRewards["14c"] > 0.1:
            this._GainsDisplayList[s][1] *= (1 + cache.DNSM.BoxRewards["14c"] / 100)
if this._isThisAutoClaimed == 0:
    this._NumOfItems = max(min(len(this._GainsDisplayList), 15) - 4, 0)
    this._UIimginst = []
    this._UIimginst.push("k")
    attachImageToActor(
        addImgInst("UIafktop.png"), this.actor, 0, 0, 1
    )
    if len(this._GainsDisplayList) > 4:
        for index2 in range(round(min(len(this._GainsDisplayList), 15) - 4)):
            attachImageToActor(
                addImgInst("UIafkmid.png"), this.actor, 0, 136 + 22 * index2, 1
            )
    this._UIimginst.push("k")
    attachImageToActor(
        addImgInst("UIafkbot.png"), this.actor, 0, 136
          + 22 * round(max(min(len(this._GainsDisplayList), 15) - 4, 0)), 1
    )
    t = CustomMaps.AFKicons
    temp = save.MonsterDefinitionsGET
    attachImageToActor(
        addImgInst(
            t[str(temp[save.AFKtarget].AFKtype)] + ".png"
        ), this.actor, 12, 5, 1
    )
    u = []
    this._ImgInstances = []
    t = CustomMaps.AFKicons
    temp = save.MonsterDefinitionsGET
    u.push(addImgInst(t[str(temp[save.AFKtarget].AFKtype)] + ".png"))
    AdjustImgInst("width", this._ImgInstances[0], -100)
    attachImageToActor(this._ImgInstances[0], this.actor, 241, 5, 1)
    if this._EnableDOUBLER == 1:
        if save.CurrenciesOwned.AFKdoubles > 0:
            this._ImgInstances.push(addImgInst("UIafkdouble.png"))
        else:
            this._ImgInstances.push(addImgInst("UIafkdoubleB.png"))
    else:
        this._ImgInstances.push(addImgInst("Blank.png"))
    this._ImgInstances.push(addImgInst("UIafkclaim.png"))
    this._ImgInstances.push(addImgInst("FdWar.png"))
    attachImageToActor(this._ImgInstances[1], this.actor, 13, 185
      + 22 * round(max(min(len(this._GainsDisplayList), 15) - 4, 0)), 1)
    attachImageToActor(this._ImgInstances[2], this.actor, 177, 189
      + 22 * round(max(min(len(this._GainsDisplayList), 15) - 4, 0)), 1)
    this._MouseDownY = 187 + 22 * round(max(min(len(this._GainsDisplayList), 15)
      - 4, 0))
    if save.CurrenciesOwned.AFKdoubles == 0 and save.GemsOwned < 50:
        setFilterForImage(
            this._ImgInstances[1],
            createSaturationFilter(0)
        )
    t = cache.DNSM
    if cache.DNSM.AFKfoodConsumeWARNING is set
        and len(cache.DNSM.AFKfoodConsumeWARNING) > 1:
        this._AwayGainFoodMulti = cache.DNSM.AFKfoodConsumeWARNING[0]
            / (cache.DNSM.AFKfoodConsumeWARNING[1] + 0.01)
        if this._AwayGainFoodMulti > 1.2:
            attachImageToActor(this._ImgInstances[3], this.actor, 256, 30, 1)
    u = []
    t = cache.DNSM
    cache.DNSM.AFKfoodConsumeWARNING = u
    if len(this._GainsDisplayList) > 10:
        this.actor.setY(
            this.actor.getY() - 65
        )
else:
    runLater(250, this.actor):
        this._customEvent_AutoClaimio()
save.CloudsaveTimer += 1
SaveGamee()
this.addListener(
    this.actor.whenDrawing,
    v(this, this._event_Drawing)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Click)
)
this.addListener(
    Script.engine.whenMousePressed,
    v(this, this._event_Click2)
)
this.addListener(
    Script.engine.whenAnyKeyReleased,
    v(this, this._event_AnyKey)
)
this.addListener(
    Script.engine.whenAnyKeyPressed,
    v(this, this._event_AnyKeyCopy)
)
```

**Uses:** `AFKgainrates`, `AdjustImgInst`, `ArbitraryCode`, `GuildBonuses`, `HourlyKillRate`, `RunCodeOfTypeXforThingY`, `SaveGamee`, `Talent`, `TotalStats`, `WorkbenchStuff`, `_customEvent_AutoClaimio`, `addImgInst`, `addListener`, `anchorToScreen`, `getValue`, `getY`, `push`, `setY`, `shout`, `substring`, `v`  
**Reads:** `AFKtarget`, `BuffsActive`, `Cards`, `CloudsaveTimer`, `CurrenciesOwned`, `CurrentMap`, `CustomLists`, `CustomMaps`, `DNSM`, `DummyMap`, `EquipmentOrder`, `GemsOwned`, `ItemDefinitionsGET`, `MapMonstersList`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsList`, `OptionsListAccount`, `PixelHelperActor`  
