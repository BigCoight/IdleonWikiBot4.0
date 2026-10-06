# ActorEvents_290

2 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Click2](#_event_click2)
- [_event_information](#_event_information)

---

### _event_Click2

**Tables:** `CompanionDB[*][0]`

```python
OtherPlayers_entry = save.OtherPlayers[this._PlayerSelected]
if this.wrapper.enabled and this._GenINFO[8] == 1:
    value = null != FirebaseStorage.getCurrentCompanion()
    this._ImgInstances[2][0] = 0
    if (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
        and getMouseX() > this.actor.getX() + 331 - getScreenX()
        and getMouseX() < this.actor.getX() + 384 - getScreenX()
        and getMouseY() > this.actor.getY() - 20 - getScreenY()
        and getMouseY() < this.actor.getY() + 30 - getScreenY():
        runLater(10, this.actor) given t:
            save.MenuType2 = 0
            save.PixelHelperActor[18] = "none"
            for index in range(len(this._PetActors)):
                recycleActor(this._PetActors[index])
            recycleActor(this.actor)
    if this._TradeStatus == 1:
        if IsXYmouseWithinBounds(365, 549, 123, 173) == 1:
            if this._TradeProgress == 0:
                this._TradeProgress = 1
            elif this._TradeProgress == 1:
                i = save.OtherPlayers
                if this._PlayerSelected in save.OtherPlayers and value:
                    if "Nothing" != this._TradeWords[1]:
                        this._TradeProgress = 2
                        if "Nothing!!!" == this._TradeWords[5]
                            or "" == OtherPlayers_entry.ActorEvents_20._PetString:
                            FirebaseStorage.sendTradeOffer(
                                this._PlayerSelected,
                                FirebaseStorage.getCurrentCompanion(), ""
                            )
                        else:
                            FirebaseStorage.sendTradeOffer(
                                this._PlayerSelected,
                                FirebaseStorage.getCurrentCompanion(), OtherPlayers_entry.ActorEvents_20._PetString
                            )
                    else:
                        this._TradeProgress = 9
                else:
                    this._TradeProgress = 3
        if IsXYmouseWithinBounds(728, 837, 266, 326) == 1
            and Stuff2("PetBonusTokensLeft", 0, 0) >= 1:
            if str(this._TradeWords[6]) not in str(save.OptionsListAccount[606]).split(","):
                if "" == save.OptionsListAccount[606]:
                    save.OptionsListAccount[606] = str(this._TradeWords[6])
                else:
                    save.OptionsListAccount[606] += ("," + this._TradeWords[6])
    elif save.MenuType == 0
        and save.MenuType2 == 0
        or save.MenuType == 6
        and save.AttackSelected == -1:
        if IsXYmouseWithinBounds(this.actor.getX() + 20 - getScreenX(), this.actor.getX() + 326 - getScreenX(), this.actor.getY() + 116 - getScreenY(), this.actor.getY() + 262 - getScreenY()) == 1:
            if save.MenuType == 0
                and save.MenuType2 == 0
                or save.MenuType == 6
                and save.AttackSelected == -1:
                this._DummyNumber = min(
                    floor(
                        (
                            getMouseX()
                            - (
                                this.actor.getX() + 20
                                - getScreenX()
                            )
                        ) / 78
                    ), 3
                ) + 4
                    * min(
                        floor(
                            (
                                getMouseY()
                                - (
                                    this.actor.getY() + 116
                                    - getScreenY()
                                )
                            ) / 74
                        ), 1
                    )
                if "Blank" != this._ImgInstances[4][floor(this._GenINFO[0] / 2)][floor(this._DummyNumber + 8 * (this._GenINFO[0] - 2 * floor(this._GenINFO[0] / 2)))]:
                    i = save.ItemDefinitionsGET
                    r = str(this._ImgInstances[4][floor(this._GenINFO[0]
                      / 2)][floor(this._DummyNumber
                      + 8 * (this._GenINFO[0]
                      - 2 * floor(this._GenINFO[0] / 2)))]) in save.ItemDefinitionsGET
                else:
                    r = false
                if r:
                    save.ShowItemDescriptionBox = 1
                    save.ItemToDisplayStats = str(this._ImgInstances[4][floor(this._GenINFO[0]
                      / 2)][floor(this._DummyNumber
                      + 8 * (this._GenINFO[0] - 2 * floor(this._GenINFO[0] / 2)))])
                    save.ItemMapToDisplayStats = new StringMap()
                    save.PixelHelperActor[0].ActorEvents_29._ScrollCircleINFO[59] = 1
                    save.ItemMapToDisplayStats.SuperFunItemDisplayType = "Inventory"
                    save.ItemMapToDisplayStats.YesOtherPlayersItem = "yes"
        elif IsXYmouseWithinBounds(this.actor.getX() + 101 - getScreenX(), this.actor.getX() + 132 - getScreenX(), this.actor.getY() + 262 - getScreenY(), this.actor.getY() + 289 - getScreenY()) == 1:
            this._GenINFO[0] = max(this._GenINFO[0] - 1, 0)
        elif IsXYmouseWithinBounds(this.actor.getX() + 212 - getScreenX(), this.actor.getX() + 243 - getScreenX(), this.actor.getY() + 262 - getScreenY(), this.actor.getY() + 289 - getScreenY()) == 1:
            this._GenINFO[0] = min(this._GenINFO[0] + 1, 2)
        elif IsXYmouseWithinBounds(this.actor.getX() + 232 - getScreenX(), this.actor.getX() + 279 - getScreenX(), this.actor.getY() + 6 - getScreenY(), this.actor.getY() + 45 - getScreenY()) == 1:
            if save.Tasks[5][0] == 20:
                TaskProgress(0, 8, "total", 1)
            if this._GenINFO[4] == 0:
                FirebaseStorage.addFriend(this._PlayerSelected)
                this._GenINFO[2] = 0
                this._GenINFO[3] = this._PlayerSelected
            else:
                this._GenINFO[2] = 3
        elif IsXYmouseWithinBounds(this.actor.getX() + 280 - getScreenX(), this.actor.getX() + 327 - getScreenX(), this.actor.getY() + 6 - getScreenY(), this.actor.getY() + 45 - getScreenY()) == 1:
            if this._GenINFO[9] == 0:
                i = save.OtherPlayers
                if this._PlayerSelected in save.OtherPlayers:
                    if len(FirebaseStorage.getPartyMembers()) == 0:
                        this._GenINFO[9] = 1
                        FirebaseStorage.requestPartyInvite(this._PlayerSelected)
                    else:
                        FirebaseStorage.partySendInvite(this._PlayerSelected)
                        this._GenINFO[9] = 2
                        if save.QuestStatus.Toadstall1[1] == 0:
                            save.QuestStatus.Toadstall1[1] = 1
                    runLater(3000, this.actor):
                        this._GenINFO[9] = 0
        elif IsXYmouseWithinBounds(this.actor.getX() + 232 - getScreenX(), this.actor.getX() + 279 - getScreenX(), this.actor.getY() + 46 - getScreenY(), this.actor.getY() + 85 - getScreenY()) == 1:
            if this._GenINFO[7] == 0:
                i = save.OtherPlayers
                if this._PlayerSelected in save.OtherPlayers:
                    this._DummyText = str(save.OptionsListAccount[37])
                    this._DummyText2 = str(OtherPlayers_entry.ActorEvents_20._Pinfo[2])
                    if "" != this._DummyText and "" == this._DummyText2:
                        if len(save.PixelHelperActor[6].ActorEvents_312._GenINFO[55]) < save.PixelHelperActor[6].ActorEvents_312._GenINFO[99]:
                            FirebaseStorage.sendGuildInvite(this._PlayerSelected)
                            this._GenINFO[7] = 2
                        else:
                            this._GenINFO[7] = 4
                    elif "" == this._DummyText and "" != this._DummyText2:
                        if save.OptionsListAccount[26] == 0:
                            FirebaseStorage.requestJoinGuild(
                                this._DummyText2,
                                str(save.UserInfo[0]),
                                round(save.Lv0[0])
                            )
                        this._GenINFO[7] = 1
                    else:
                        this._GenINFO[7] = if "" == this._DummyText and "" == this._DummyText2 then 5 else 3
                    runLater(3000, this.actor):
                        this._GenINFO[7] = 0
        elif IsXYmouseWithinBounds(this.actor.getX() + 280 - getScreenX(), this.actor.getX() + 327 - getScreenX(), this.actor.getY() + 46 - getScreenY(), this.actor.getY() + 85 - getScreenY()) == 1:
            if this._TradeInitialIssue == 0:
                if save.CurrentMap != 41:
                    i = save.OtherPlayers
                    if this._PlayerSelected in save.OtherPlayers:
                        if this._TradeStatus == 0:
                            this._TradeStatus = 1
                            save.MenuType2 = 73
                            this._ImgInstances[10][0] = 257
                            this._ImgInstances[10][1] = 184
                            attachImageToActor(this._ImgInstances[14], this.actor, floor(-306
                              + this._Xdraw), floor(-278
                              + this._Ydraw), 1)
                            this._ImgInstancesON[14] = 1
                            this._PetActors = []
                            save.DummyText = "a"
                            save.DummyText3 = "PetInTerritoryBattle"
                            createRecycledActor(
                                getActorType(1), 0, 0, 0
                            )
                            getLastCreatedActor().disableActorDrawing()
                            this._PetActors.push(getLastCreatedActor())
                            save.DummyText = "a"
                            save.DummyText3 = "PetInTerritoryBattle"
                            createRecycledActor(
                                getActorType(1), 0, 0, 0
                            )
                            getLastCreatedActor().disableActorDrawing()
                            this._PetActors.push(getLastCreatedActor())
                            this._DN2 = 0
                            this._DummyNumber = 0
                            if value
                                and FirebaseStorage.getCurrentCompanion().split(",")[1] == 1:
                                this._DummyNumber = 1
                            if "" != OtherPlayers_entry.ActorEvents_20._PetString
                                and OtherPlayers_entry.ActorEvents_20._PetString.split(",")[1] == 1:
                                this._DN2 = 1
                            temp = 0
                            while temp < 2:
                                o = temp
                                temp += 1
                                if o == 0
                                    and this._DummyNumber == 1
                                    or o == 1
                                    and this._DN2 == 1:
                                    this._DummyText2 = if o == 0
                                        then str(CustomLists.CompanionDB[floor(FirebaseStorage.getCurrentCompanion().split(",")[0])][0])
                                        else str(CustomLists.CompanionDB[floor(OtherPlayers_entry.ActorEvents_20._PetString.split(",")[0])][0])
                                    this._PetActors[o].ActorEvents_1._MonsterType = this._DummyText2
                                    i = save.MonsterDefinitionsGET
                                    r = i[this._PetActors[o].ActorEvents_1._MonsterType].DeathFrame
                                    this._PetActors[o].ActorEvents_1._DeathFrame = r
                                    i = save.MonsterDefinitionsGET
                                    i = i[this._PetActors[o].ActorEvents_1._MonsterType].MovingFrame
                                    this._PetActors[o].ActorEvents_1._MovingFrame = i
                                    this._PetActors[o].growTo(200
                                      * pow(-1, o) / 100, 2, 0.01, Easing.linear)
                                    this._PetActors[o].enableActorDrawing()
                                    this._PetActors[o].setX(round(180 + 415 * o))
                                    this._PetActors[o].setY(round(100
                                      - save.MonsterDefinitionsGET[this._DummyText2].HeightOfMonster
                                      + (save.MonsterDefinitionsGET[this._DummyText2].HeightOfMonster
                                      - 50) / 2 + 46))
                                    this._PetActors[o].setAnimation(this._DummyText2)
                            this._TradeWords = []
                            this._TradeWords.push(save.UserInfo[0])
                            if value
                                and FirebaseStorage.getCurrentCompanion().split(",")[1] == 1:
                                r = this._TradeWords
                                i = save.MonsterDefinitionsGET
                                r.push(i[str(CustomLists.CompanionDB[floor(FirebaseStorage.getCurrentCompanion().split(",")[0])][0])].Name)
                                this._TradeWords.push(FirebaseStorage.getCurrentCompanion().split(",")[4])
                            else:
                                this._TradeWords.push("Nothing")
                                this._TradeWords.push(0)
                            this._TradeWords.push("filler")
                            this._TradeWords.push(this._PlayerSelected)
                            if "" != OtherPlayers_entry.ActorEvents_20._PetString:
                                if OtherPlayers_entry.ActorEvents_20._PetString.split(",")[1] == 1:
                                    r = this._TradeWords
                                    i = save.MonsterDefinitionsGET
                                    r.push(i[str(CustomLists.CompanionDB[floor(OtherPlayers_entry.ActorEvents_20._PetString.split(",")[0])][0])].Name)
                                else:
                                    this._TradeWords.push("Nothing!!!")
                                this._TradeWords.push(OtherPlayers_entry.ActorEvents_20._PetString.split(",")[0])
                                this._TradeWords.push(OtherPlayers_entry.ActorEvents_20._PetString.split(",")[4])
                            else:
                                this._TradeWords.push("Nothing")
                                this._TradeWords.push(0)
                                this._TradeWords.push(0)
                    else:
                        this._TradeInitialIssue = 1
                else:
                    this._TradeInitialIssue = 5
        elif IsXYmouseWithinBounds(this.actor.getX() + 240 - getScreenX(), this.actor.getX() + 315 - getScreenX(), this.actor.getY() + 86 - getScreenY(), this.actor.getY() + 110 - getScreenY()) == 1
            and this._GenINFO[5] == 1
            and this._GenINFO[2] == -1:
            this._GenINFO[5] = 0
            this._GenINFO[6] = 0
            runLater(1000 * randomFloatBetween(1, 2.5), this.actor) given t:
                this._GenINFO[6] = 1
                runLater(3000, this.actor):
                    this._GenINFO[6] = 2
```

**Uses:** `IsXYmouseWithinBounds`, `Stuff2`, `TaskProgress`, `disableActorDrawing`, `enableActorDrawing`, `getX`, `getY`, `growTo`, `push`, `setAnimation`, `setX`, `setY`, `split`  
**Reads:** `AttackSelected`, `CurrentMap`, `CustomLists`, `DummyText`, `DummyText3`, `ItemDefinitionsGET`, `ItemMapToDisplayStats`, `ItemToDisplayStats`, `Lv0`, `MenuType`, `MenuType2`, `MonsterDefinitionsGET`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `QuestStatus`, `ShowItemDescriptionBox`, `Tasks`, `UserInfo`  

### _event_information

**Inputs:** `graphics`, `t`, `i`

**Tables:** `ClassNames[*]`, `CompanionDB[*][0]`, `CompanionDB[*][1]`

```python
if this.wrapper.enabled:
    setDrawingLayerToActorLayer(this.actor)
    graphics.setFont(getFont(598))
    graphics.drawString("y", 282, 47)
    graphics.drawString("`", 244, 87)
    save.CurrentMap
    if this._TradeStatus == 1:
        setDrawingLayerToSceneLayer()
        if len(this._TradeWords) > 1:
            if "Nothing" != this._TradeWords[5]:
                graphics.setFont(getFont(734))
                graphics.drawString("染", 364, 0)
                if Stuff2("PetBonusTokensLeft", 0, 0) >= 1
                    and (not isMouseDown() or IsXYmouseWithinBounds(728, 837, 266, 326) != 1):
                    graphics.drawString("柱", 485, 94)
                graphics.setFont(getFont(223))
                this._DummyText = "You_have_" + Stuff2("PetBonusTokensLeft", 0, 0)
                graphics.drawString(
                    this._DummyText,
                    round(523 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 28
                )
                t = save.MonsterDefinitionsGET
                this._DummyText = "Acquire_the_bonus_of_"
                  + t[str(CustomLists.CompanionDB[floor(this._TradeWords[6])][0])].Name
                  + ",_which_is:"
                graphics.drawString(
                    this._DummyText,
                    round(530 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 51
                )
                this._DummyText = StringTools.replace(str(CustomLists.CompanionDB[floor(this._TradeWords[6])][1]), "{", "+")
                graphics.drawString(
                    this._DummyText,
                    round(530 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), 70
                )
            graphics.setFont(getFont(472))
            this._DummyText = str(this._TradeWords[0])
            graphics.drawString(
                this._DummyText,
                round(-54 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), -167
            )
            this._DummyText = str(this._TradeWords[4])
            graphics.drawString(
                this._DummyText,
                round(364 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), -167
            )
            this._DummyText = str(this._TradeWords[1])
            if this._TradeWords[2] == 1:
                graphics.setFont(getFont(475))
                this._DummyText += "{"
            else:
                graphics.setFont(getFont(109))
            graphics.drawString(
                this._DummyText,
                round(-54 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), -29
            )
            this._DummyText = str(this._TradeWords[5])
            if this._TradeWords[7] == 1:
                graphics.setFont(getFont(475))
                this._DummyText += "{"
            else:
                graphics.setFont(getFont(109))
            graphics.drawString(
                this._DummyText,
                round(364 - graphics.font.getTextWidth(this._DummyText)
                  / Engine.SCALE / 2), -29
            )
            if "Nothing!!!" == this._TradeWords[5]:
                graphics.setFont(getFont(473))
                this._DummyText = "Their_pet_is"
                graphics.drawString(
                    this._DummyText,
                    round(364 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), -124
                )
                this._DummyText = "UNTRADEABLE!"
                graphics.drawString(
                    this._DummyText,
                    round(364 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), -104
                )
                this._DummyText = "You_will_get_nothing"
                graphics.drawString(
                    this._DummyText,
                    round(364 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), -70
                )
            if this._TradeProgress == 0:
                this._DummyText = "洛"
            elif this._TradeProgress == 1:
                this._DummyText = "洞"
            elif this._TradeProgress == 2:
                this._DummyText = "洋"
            else:
                graphics.setFont(getFont(473))
                this._DummyText = "ERROR..."
                graphics.drawString(
                    this._DummyText,
                    round(156 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), -66
                )
                graphics.setFont(getFont(109))
                this._DummyText = if this._TradeProgress == 9 then "You_can't_start_a_trade_with_nothing..." else "Player_left_map_or_disconnected..."
                graphics.drawString(
                    this._DummyText,
                    round(156 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), -46
                )
                this._DummyText = if this._TradeProgress == 9 then "They_need_to_initiate_the_trade!" else "Please_try_again_later!"
                graphics.drawString(
                    this._DummyText,
                    round(156 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), -26
                )
                this._DummyText = "temp"
            graphics.setFont(getFont(318))
            graphics.drawString(this._DummyText, 30, -75)
            if this._TradeProgress == 2:
                graphics.setFont(getFont(109))
                this._DummyText = this._TradeWords[4] + "_must_visit"
                graphics.drawString(
                    this._DummyText,
                    round(186 - graphics.font.getTextWidth(this._DummyText)
                      / Engine.SCALE / 2), -66
                )
            setDrawingLayerToActorLayer(this.actor)
    graphics.setFont(getFont(33))
    this._Xdraw = 86
    this._Ydraw = 9
    this._DummyText = this._PlayerSelected
    graphics.setFont(getFont(472))
    graphics.drawString(this._DummyText, this._Xdraw, this._Ydraw)
    this._Xdraw = 86
    this._Ydraw = 24
    this._DummyText = "歯" + this._ImgInstances[7]
    graphics.setFont(getFont(33))
    graphics.drawString(this._DummyText, this._Xdraw, this._Ydraw)
    if this._GenINFO[2] == 0:
        graphics.setFont(getFont(75))
        graphics.drawString("Adding_Friend...", 212, -12)
    elif this._GenINFO[2] == 1:
        graphics.setFont(getFont(137))
        graphics.drawString("Friend_Added!temp~)", 208, -12)
    elif this._GenINFO[2] == 3:
        graphics.setFont(getFont(223))
        graphics.drawString("Already_Friends", 207, -12)
    elif this._GenINFO[6] == 0:
        graphics.setFont(getFont(75))
        graphics.drawString("Reporting_Player...", 212, -12)
    elif this._GenINFO[6] == 1:
        graphics.setFont(getFont(137))
        graphics.drawString("Report_Filed!_Thanks_bro!", 182, -12)
    elif this._GenINFO[6] == 3:
        graphics.setFont(getFont(223))
        if this._GenINFO[10] == 1:
            graphics.drawString("Beginning_trade...", 218, -12)
    elif this._GenINFO[6] == 3:
        graphics.setFont(getFont(109))
        graphics.drawString("Re-Enter_Map_To_Trade_Again", 170, -12)
    elif this._GenINFO[7] != 0:
        if this._GenINFO[7] == 2:
            graphics.setFont(getFont(137))
            this._DummyText = "Guild_invite_sent! "
        elif this._GenINFO[7] == 3:
            graphics.setFont(getFont(315))
            this._DummyText = "You're_both_in_guilds_already!"
        elif this._GenINFO[7] == 4:
            graphics.setFont(getFont(315))
            this._DummyText = "Your_guild_is_already_full!"
        elif this._GenINFO[7] == 5:
            graphics.setFont(getFont(315))
            this._DummyText = "Neither_of_you_are_in_guilds._Either_make_your_own_or_find_someone_in_a_Guild."
        else:
            graphics.setFont(getFont(137))
            this._DummyText = "Request_to_join_their_guild_sent!"
        graphics.drawString(
            this._DummyText,
            round(267 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), -10
        )
    elif this._TradeInitialIssue != 0:
        if this._TradeInitialIssue == 1:
            graphics.setFont(getFont(109))
            this._DummyText = "Trade_failed,_other_player_left_the_map!"
        elif this._TradeInitialIssue == 2:
            graphics.setFont(getFont(109))
            this._DummyText = "Can't_trade,_your_pet_is_untradeable!"
        elif this._TradeInitialIssue == 4:
            graphics.setFont(getFont(109))
            this._DummyText = "Can't_trade,_you_dont_have_a_pet_following_you!_Talk_to_the_Dog,_and_click_MANAGE_button!"
        elif this._TradeInitialIssue == 5:
            graphics.setFont(getFont(109))
            this._DummyText = "Can't_trade_inside_Companion_Park,_leave_and_try_again!"
        else:
            graphics.setFont(getFont(109))
            this._DummyText = "Something_went_wrong..._try_again_later."
        graphics.drawString(
            this._DummyText,
            round(267 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), -10
        )
    if this._GenINFO[9] != 0:
        this._DummyNumber = if this._GenINFO[7] != 0 then -25 else -10
        graphics.setFont(getFont(137))
        if this._GenINFO[9] == 1:
            this._DummyText = "Request_to_join_their_party_sent! "
        elif this._GenINFO[9] == 2:
            this._DummyText = "Party_invite_sent! "
        graphics.drawString(
            this._DummyText,
            round(267 - graphics.font.getTextWidth(this._DummyText)
              / Engine.SCALE / 2), this._DummyNumber
        )
    graphics.setFont(getFont(33))
    this._DummyList = str(CustomLists.ClassNames[floor(this._ImgInstances[8])]).split("temp")
    for n in range(len(this._DummyList)):
        this._Ydraw = if len(this._DummyList) == 1 then 52 else 46 + 14 * n
        this._DummyText = str(this._DummyList[n])
        this._Xdraw = round(170 - graphics.font.getTextWidth(this._DummyText)
          / Engine.SCALE / 2)
        graphics.drawString(this._DummyText, this._Xdraw, this._Ydraw)
    for n in range(4):
        this._Xdraw = 52 + 114 * (n - 2 * floor(n / 2))
        this._Ydraw = 84 + 12 * floor(n / 2)
        if n == 4:
            this._Xdraw = round(274 - (37
              + graphics.font.getTextWidth(str(this._ImgInstances[6][4]))
              / Engine.SCALE) / 2)
            this._Ydraw = 93
        if n < 4:
            graphics.drawString(str(this._ImgInstances[6][n]), this._Xdraw, this._Ydraw)
    graphics.setFont(getFont(33))
    if this._GenINFO[0] > 0:
        graphics.drawString("<", 108, 266)
    if this._GenINFO[0] < 2:
        graphics.drawString(">", 221, 266)
    this._DummyText = if this._GenINFO[0] == 0 then "EQUIPMENT" else if this._GenINFO[0] == 1 then "SPECIALS" else "TOOLS"
    graphics.drawString(
        this._DummyText,
        round(173 - graphics.font.getTextWidth(this._DummyText) / Engine.SCALE / 2), 268
    )
    graphics.translateToScreen()
```

**Uses:** `IsXYmouseWithinBounds`, `Stuff2`, `drawString`, `getTextWidth`, `setFont`, `split`, `translateToScreen`  
**Reads:** `CurrentMap`, `CustomLists`, `MonsterDefinitionsGET`  
