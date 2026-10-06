# ActorEvents_53

3 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Click](#_event_click)
- [_event_Drawing](#_event_drawing)
- [_event_EveryNsecs](#_event_everynsecs)

---

### _event_Click

**Tables:** `StarQuests[*][1]`, `StarQuests[*][2]`, `StarQuests[*][5]`, `StarQuests[*][6]`, `StarQuests[*][7]`, `StarQuests[*][8]`, `WorshipBASEinfos[*][8]`

```python
getCurrentFrame_value = floor(this.actor.getCurrentFrame() / 2)
StarQuests_entry2 = str(CustomLists.StarQuests[getCurrentFrame_value][5])
StarQuests_entry = str(CustomLists.StarQuests[getCurrentFrame_value][7])
WorshipBASEinfos_entry = CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][8]
if this.wrapper.enabled:
    if "StarSign" == this.actor.getAnimation()
        and MiningChance() == 0
        and MovementBlocker() == 1
        and save.NPCdialogue.Telescope >= 1:
        runLater(10, this.actor) given t:
            if IsXYmouseWithinBounds(this.actor.getX() - getScreenX() - 6, this.actor.getX() - getScreenX() + 36, this.actor.getY() - getScreenY() - 6, this.actor.getY() - getScreenY() + 36) == 1:
                if CustomLists.StarQuests[getCurrentFrame_value][8] < 3:
                    ProgressStarsign(
                        getCurrentFrame_value,
                        save.CharacterClass
                    )
                if not (this.actor.getCurrentFrame() != 7
                    and this.actor.getCurrentFrame() != 6
                    or save.QuestComplete.Walupiggy2 != 0
                    or save.QuestStatus.Walupiggy2[0] != 5):
                    save.QuestStatus.Walupiggy2[0] = 6
                if (this.actor.getCurrentFrame() == 28 or this.actor.getCurrentFrame() == 29)
                    and len(str(save.StarSignProg[getCurrentFrame_value][0])) >= 1
                    and save.QuestComplete.Walupiggy4 == 0
                    and save.QuestStatus.Walupiggy4[0] == 0:
                    save.QuestStatus.Walupiggy4[0] = 1
                save.DummyText3 = "KillDialogueOnClick"
                i = []
                save.SuperDL = i
                save.SuperDL[0] = round(min(getSceneWidth()
                  - 183, max(16, CustomLists.StarQuests[getCurrentFrame_value][1])))
                save.SuperDL[1] = round(CustomLists.StarQuests[getCurrentFrame_value][2])
                if save.SuperDL[1] < 10:
                    save.SuperDL[1] += 165
                save.DummyText2 = ""
                if len(str(save.StarSignProg[getCurrentFrame_value][0])) < CustomLists.StarQuests[getCurrentFrame_value][5]:
                    if str(save.Number2Letter[save.GetPlayersUsernames.indexOf(save.UserInfo[0])]) not in str(save.StarSignProg[getCurrentFrame_value][0]):
                        save.DummyText2 = "temp@_Not_done_by_this_player_yet."
                    else:
                        save.DummyText2 = "temp@_This_player_has_done_this."
                if save.CurrentMap < 50:
                    i = str(DialogueETC("Constellation_A-"
                      + floor(1 + this.actor.getCurrentFrame()
                      / 2), StringTools.replace(StringTools.replace(StarQuests_entry, "{", str(len(str(save.StarSignProg[getCurrentFrame_value][0])))), "}", StarQuests_entry2)
                      + save.DummyText2, save.SuperDL[0], save.SuperDL[1]))
                elif save.CurrentMap < 100:
                    i = str(DialogueETC("Constellation_B-"
                      + floor(1 + this.actor.getCurrentFrame()
                      / 2 - 12), StringTools.replace(StringTools.replace(StarQuests_entry, "{", str(len(str(save.StarSignProg[getCurrentFrame_value][0])))), "}", StarQuests_entry2)
                      + save.DummyText2, save.SuperDL[0], save.SuperDL[1]))
                elif save.CurrentMap < 150:
                    i = str(DialogueETC("Constellation_C-"
                      + floor(1 + this.actor.getCurrentFrame()
                      / 2 - 23), StringTools.replace(StringTools.replace(StarQuests_entry, "{", str(len(str(save.StarSignProg[getCurrentFrame_value][0])))), "}", StarQuests_entry2)
                      + save.DummyText2, save.SuperDL[0], save.SuperDL[1]))
                elif save.CurrentMap < 200:
                    i = str(DialogueETC("Constellation_D-"
                      + floor(1 + this.actor.getCurrentFrame()
                      / 2 - 34), StringTools.replace(StringTools.replace(StarQuests_entry, "{", str(len(str(save.StarSignProg[getCurrentFrame_value][0])))), "}", StarQuests_entry2)
                      + save.DummyText2, save.SuperDL[0], save.SuperDL[1]))
                elif save.CurrentMap < 250:
                    i = str(DialogueETC("Constellation_E-"
                      + floor(1 + this.actor.getCurrentFrame()
                      / 2 - 44), StringTools.replace(StringTools.replace(StarQuests_entry, "{", str(len(str(save.StarSignProg[getCurrentFrame_value][0])))), "}", StarQuests_entry2)
                      + save.DummyText2, save.SuperDL[0], save.SuperDL[1]))
                else:
                    i = str(DialogueETC("Constellation_F-"
                      + floor(1 + this.actor.getCurrentFrame()
                      / 2 - 54), StringTools.replace(StringTools.replace(StarQuests_entry, "{", str(len(str(save.StarSignProg[getCurrentFrame_value][0])))), "}", StarQuests_entry2)
                      + save.DummyText2, save.SuperDL[0], save.SuperDL[1]))
                save.DummyText = i
                runLater(30, this.actor):
                    if len(str(save.StarSignProg[getCurrentFrame_value][0])) >= CustomLists.StarQuests[getCurrentFrame_value][5]
                        and save.StarSignProg[getCurrentFrame_value][1] == 0:
                        if getCurrentFrame_value == 1:
                            save.QuestStatus.Telescope1[0] = 1
                        save.StarSignProg[getCurrentFrame_value][1] = 1
                        save.OptionsListAccount[40] = round(save.OptionsListAccount[40]
                          + CustomLists.StarQuests[getCurrentFrame_value][6])
                        this.actor.setCurrentFrame(
                            this.actor.getCurrentFrame() + 1
                        )
    if "Worship" == this.actor.getAnimation()
        and IsXYmouseWithinBounds(this.actor.getX() - getScreenX() - 21, this.actor.getX() - getScreenX() + 109, this.actor.getY() - getScreenY() - 60, this.actor.getY() - getScreenY() + 63) == 1
        and (save.MenuType == 0 or save.MenuType == 6 and save.AttackSelected == -1)
        and save.MenuType2 == 0
        and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -1
        and save.PixelHelperActor[7].ActorEvents_340._GenINFO[11] == -1:
        save.BlockMovement = 1
        if save.Lv0[9] > 0:
            save.DummyText3 = "no"
            t = save.PlayerDATABASE
            t = keys(t)
            i = len(t)
            s = 0
            while s < i:
                r = t[s++]
                if save.PlayerDATABASE[str(r)].Lv0[9] >= WorshipBASEinfos_entry:
                    save.DummyText3 = "yes"
            if save.Lv0[9] >= WorshipBASEinfos_entry:
                save.DummyText3 = "yes"
            if "yes" == save.DummyText3:
                save.PixelHelperActor[7].ActorEvents_340._GenINFO[10][0] = this.actor.getX()
                  - 71
                save.PixelHelperActor[7].ActorEvents_340._GenINFO[10][1] = this.actor.getY()
                  - 193
                save.PixelHelperActor[7].ActorEvents_340._GenINFO[6] = WorshipStuff("TrialType", save.CurrentMap)
            else:
                runLater(10, this.actor) given t:
                    save.DummyText3 = "KillDialogueOnClick"
                    save.SuperDL = []
                    save.SuperDL.push(
                        this.actor.getX() - 78
                    )
                    save.SuperDL.push(
                        this.actor.getY() - 88
                    )
                    save.DummyText = str(DialogueETC("Worship_Totem", "The_skulls_stare_disappointingly_at_you_and_your_whole_family._Return_when_any_character_has_Lv._"
                      + WorshipBASEinfos_entry
                      + "_Worship.", save.SuperDL[0], save.SuperDL[1]))
        else:
            runLater(10, this.actor) given t:
                save.DummyText3 = "KillDialogueOnClick"
                save.SuperDL = []
                save.SuperDL.push(
                    this.actor.getX() - 78
                )
                save.SuperDL.push(
                    this.actor.getY() - 77
                )
                save.DummyText = str(DialogueETC("Worship_Totem", "Visit_World_3_on_this_character_to_unlock_TOWER_DEFENCE_mode_and_interact_with_this_totem...", save.SuperDL[0], save.SuperDL[1]))
```

**Uses:** `DialogueETC`, `IsXYmouseWithinBounds`, `MiningChance`, `MovementBlocker`, `ProgressStarsign`, `WorshipStuff`, `getAnimation`, `getCurrentFrame`, `getX`, `getY`, `indexOf`, `push`, `setCurrentFrame`  
**Reads:** `AttackSelected`, `BlockMovement`, `CharacterClass`, `CurrentMap`, `CustomLists`, `DummyText`, `DummyText2`, `DummyText3`, `GetPlayersUsernames`, `Lv0`, `MenuType`, `MenuType2`, `NPCdialogue`, `Number2Letter`, `OptionsListAccount`, `PixelHelperActor`, `PlayerDATABASE`, `QuestComplete`, `QuestStatus`, `StarSignProg`, `SuperDL`, `UserInfo`  

### _event_Drawing

**Inputs:** `e`, `i`, `s`

**Tables:** `WorshipBASEinfos[*][3]`

```python
OtherPlayers_entry = save.OtherPlayers[str(save.UserInfo[0])]
if this.wrapper.enabled:
    if "GrassShopKeep" == str(this.actor.getAnimation()):
        if this.actor.getCurrentFrame() == 3:
            if randomInt(1, 28) == 1:
                this.actor.setCurrentFrame(10)
            elif randomInt(1, 12) == 1:
                this.actor.setCurrentFrame(4)
            elif randomInt(1, 3) == 1:
                this.actor.setCurrentFrame(0)
            else:
                this.actor.setCurrentFrame(2)
        if this.actor.getCurrentFrame() == 9:
            this.actor.setCurrentFrame(0)
        if this.actor.getCurrentFrame() == 16:
            this.actor.setCurrentFrame(0)
    elif "Shop4" == str(this.actor.getAnimation()):
        if this.actor.getCurrentFrame() == 7:
            if randomInt(1, 4) == 1:
                this.actor.setCurrentFrame(8)
            else:
                this.actor.setCurrentFrame(0)
    elif "Kitchen" == str(this.actor.getAnimation())
        or "Kitchen2" == str(this.actor.getAnimation()):
        if save.Cooking[floor(this._UniqueNumber)][0] != 1:
            if save.Cooking[floor(this._UniqueNumber)][0] == 0:
                this.actor.setCurrentFrame(14)
        else:
            this.actor.setCurrentFrame(7)
        if this.actor.getCurrentFrame() == 13:
            this.actor.setCurrentFrame(0)
    elif "fire" == str(this.actor.getAnimation()):
        if this._UniqueNumber == 1
            and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] == -5:
            this._UniqueNumber = 0
            this.actor.disableActorDrawing()
        elif this._UniqueNumber == 0
            and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] != -5:
            this.actor.enableActorDrawing()
    elif "StatueMan" == str(this.actor.getAnimation()):
        if save.OptionsListAccount[69] == 0:
            if this.actor.getCurrentFrame() >= 4:
                this.actor.setCurrentFrame(0)
        elif save.OptionsListAccount[69] == 1:
            if this.actor.getCurrentFrame() < 5 or this.actor.getCurrentFrame() >= 9:
                this.actor.setCurrentFrame(5)
        elif save.OptionsListAccount[69] == 2:
            if this.actor.getCurrentFrame() < 10 or this.actor.getCurrentFrame() >= 14:
                this.actor.setCurrentFrame(10)
        elif this.actor.getCurrentFrame() < 15 or this.actor.getCurrentFrame() >= 19:
            this.actor.setCurrentFrame(15)
    elif "etc" == str(this.actor.getAnimation()):
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
        if save.OptionsListAccount[30] == 0:
            this.actor.disableActorDrawing()
        else:
            this.actor.enableActorDrawing()
    elif "DesShop" == str(this.actor.getAnimation()):
        if this.actor.getCurrentFrame() == 24:
            if randomInt(1, 15) == 1:
                this.actor.setCurrentFrame(11)
            elif randomInt(1, 8) == 1:
                this.actor.setCurrentFrame(3)
                runLater(1010, this.actor):
                    this.actor.setCurrentFrame(23)
            elif randomInt(1, 3) == 1:
                this.actor.setCurrentFrame(0)
                runLater(870, this.actor):
                    this.actor.setCurrentFrame(23)
            else:
                this.actor.setCurrentFrame(23)
    elif "Shop" == str(this.actor.getAnimation()):
        if this.actor.getCurrentFrame() == 37:
            if randomInt(1, 15) == 1:
                this.actor.setCurrentFrame(21)
            elif randomInt(1, 20) == 1:
                this.actor.setCurrentFrame(9)
                runLater(5600, this.actor):
                    this.actor.setCurrentFrame(37)
            elif randomInt(1, 3) == 1:
                this.actor.setCurrentFrame(0)
                runLater(2700, this.actor):
                    this.actor.setCurrentFrame(37)
            else:
                this.actor.setCurrentFrame(0)
                runLater(1710, this.actor):
                    this.actor.setCurrentFrame(37)
    elif "SpikeTrap" == str(this.actor.getAnimation()):
        if this.actor.getCurrentFrame() == 2 and this._UniqueNumber == 1:
            e = this.actor.getXCenter()
            i = this.actor.getY()
            o = OtherPlayers_entry.getXCenter()
            if DistanceEqn(e, i, o, OtherPlayers_entry.getYCenter()) < 38:
                cache.DNSM.HurtPlayerDN = 1
                if save.CurrentMap == 29:
                    save.DummyNumber = cache.DNSM.BossDmgValuesZ[3]
                elif save.CurrentMap == 37:
                    save.DummyNumber = 999999
                else:
                    save.DummyNumber = 250
                save.DummyText2 = str(DealDmgToPlayer(save.DummyNumber, "none", "none"))
                this._UniqueNumber = 0
                if save.CurrentMap == 37:
                    save.PlayerHP = 0
            e = this.actor.getXCenter()
            i = this.actor.getY()
            o = OtherPlayers_entry.getXCenter()
            if DistanceEqn(e, i, o, OtherPlayers_entry.getYCenter()) < 70:
                PlaySound("aSpike")
                this._UniqueNumber = 0
        if this.actor.getCurrentFrame() == 10:
            this._UniqueNumber = 1
    elif "Printer" == str(this.actor.getAnimation()):
        if this.actor.getCurrentFrame() == 15:
            this.actor.setCurrentFrame(0)
        elif this.actor.getCurrentFrame() == 31:
            this.actor.setCurrentFrame(16)
    elif "Books" == str(this.actor.getAnimation()):
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "Worship" == str(this.actor.getAnimation())
        and save.PixelHelperActor[7].ActorEvents_340._GenINFO[8] > 0
        and this._UniqueNumber != save.PixelHelperActor[7].ActorEvents_340._GenINFO[23][1]:
        if save.PixelHelperActor[7].ActorEvents_340._GenINFO[23][1] < save.PixelHelperActor[7].ActorEvents_340._GenINFO[23][0]:
            if save.PixelHelperActor[7].ActorEvents_340._GenINFO[23][1] > 0:
                this.actor.setCurrentFrame(floor(CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][3]
                  + 1))
            else:
                this.actor.setCurrentFrame(floor(CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][3]
                  + 6))
                runLater(1300, this.actor) given e:
                    this.actor.fadeTo(0, 0.5, Easing.linear)
                    this._UniqueNumber = -67
                    runLater(1850, this.actor):
                        this.actor.setCurrentFrame(floor(CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][3]))
                        this.actor.fadeTo(1, 0.2, Easing.linear)
                        this._UniqueNumber = -67
        this._UniqueNumber = save.PixelHelperActor[7].ActorEvents_340._GenINFO[23][1]
```

**Uses:** `DealDmgToPlayer`, `DistanceEqn`, `PlaySound`, `WorshipStuff`, `disableActorDrawing`, `enableActorDrawing`, `fadeTo`, `getAnimation`, `getCurrentFrame`, `getXCenter`, `getY`, `getYCenter`, `setCurrentFrame`  
**Reads:** `Cooking`, `CurrentMap`, `CustomLists`, `DNSM`, `DummyNumber`, `DummyNumbersStatManager`, `DummyText2`, `OptionsListAccount`, `OtherPlayers`, `PixelHelperActor`, `PlayerHP`, `UserInfo`  

### _event_EveryNsecs

**Inputs:** `e`

**Tables:** `WorshipBASEinfos[*][3]`

```python
if this.wrapper.enabled:
    if save.CurrentMap == 37
        and "SpikeTrap" == str(this.actor.getAnimation())
        and this.actor.getCurrentFrame() == 10:
        this.actor.setCurrentFrame(10)
    if "Anvil" == str(this.actor.getAnimation())
        and this.actor.getCurrentFrame() == 9
        and randomInt(1, 3) != 1:
        this.actor.setCurrentFrame(0)
    if "AnvilG" == str(this.actor.getAnimation()):
        if this.actor.getCurrentFrame() == 11 and randomInt(1, 3) != 1:
            this.actor.setCurrentFrame(0)
    elif "AutoArm" == str(this.actor.getAnimation()):
        if not (this.actor.getCurrentFrame() != 2
            and this.actor.getCurrentFrame() != 10):
            if randomInt(1, 7) == 1:
                this.actor.setCurrentFrame(3)
            elif randomInt(1, 6) == 1:
                this.actor.setCurrentFrame(11)
    elif "Worship" == str(this.actor.getAnimation()):
        if this.actor.getCurrentFrame() == CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][3]
            or this.actor.getCurrentFrame() == CustomLists.WorshipBASEinfos[floor(WorshipStuff("TrialType", save.CurrentMap))][3] + 5:
            this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "StarSign" == str(this.actor.getAnimation())
        or "Colosseum" == str(this.actor.getAnimation()):
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "Rop" == str(this.actor.getAnimation()):
        if save.QuestComplete.Speccius2 == 1 or Windwalker("CompassTempest", 0, 0) == 1:
            this.actor.setCurrentFrame(1)
        else:
            this.actor.setCurrentFrame(0)
    elif "Waterline" == str(this.actor.getAnimation()):
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
    elif "Chest" == str(this.actor.getAnimation()):
        if this.actor.getCurrentFrame() == 4:
            if save.MenuType == 1 and save.MenuType2 == 6:
                this.actor.setCurrentFrame(4)
            else:
                this.actor.setCurrentFrame(5)
        elif this.actor.getCurrentFrame() == 10
            and save.MenuType == 1
            and save.MenuType2 == 6:
            this.actor.setCurrentFrame(0)
    elif "BossDoor" == str(this.actor.getAnimation())
        or "BossDoor2" == str(this.actor.getAnimation()):
        this.actor.setCurrentFrame(this.actor.getCurrentFrame())
```

**Uses:** `Windwalker`, `WorshipStuff`, `getAnimation`, `getCurrentFrame`, `setCurrentFrame`  
**Reads:** `CurrentMap`, `CustomLists`, `MenuType`, `MenuType2`, `QuestComplete`  
