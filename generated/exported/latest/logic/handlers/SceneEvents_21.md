# SceneEvents_21

3 handlers that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Drawing](#_event_drawing)
- [_event_Updating](#_event_updating)
- [init](#init)

---

### _event_Drawing

**Inputs:** `graphics`, `t`, `i`

**Tables:** `RandostuffLANG[*][10]`, `RandostuffLANG[*][11]`, `RandostuffLANG[*][12]`, `RandostuffLANG[*][13]`, `RandostuffLANG[*][14]`, `RandostuffLANG[*][9]`

```python
if this.wrapper.enabled:
    save.PlayerHP = PlayerHPmax()
    if this._texthint > 0:
        graphics.alpha = this._textfade / 100
        if Language() >= 2:
            graphics.setFont(LANGUAGEfont())
        elif Language() >= 0:
            graphics.setFont(getFont(109))
        else:
            graphics.setFont(getFont(472))
        if this._texthint == 1:
            if Language() >= 0:
                graphics.drawString(
                    str(CustomLists.RandostuffLANG[floor(Language())][9]), 9, 7
                )
            else:
                graphics.drawString("HINT:_Click_the_anvil...", 9, 7)
        elif this._texthint == 2:
            if Language() >= 0:
                graphics.drawString(
                    str(CustomLists.RandostuffLANG[floor(Language())][10]), 9, 7
                )
            else:
                graphics.drawString("HINT:_Click_the_blue_ore...", 9, 7)
        elif this._texthint == 3:
            if Language() >= 0:
                graphics.drawString(
                    str(CustomLists.RandostuffLANG[floor(Language())][11]), 9, 7
                )
            else:
                graphics.drawString("HINT:_Click_the_Purple_Tree...", 9, 7)
        elif this._texthint == 4:
            if Language() >= 0:
                graphics.drawString(
                    str(CustomLists.RandostuffLANG[floor(Language())][12]), 9, 7
                )
            else:
                graphics.drawString("HINT:_Go_craft_a_better_weapon...", 9, 7)
        elif this._texthint == 5:
            if Language() >= 0:
                graphics.drawString(
                    str(CustomLists.RandostuffLANG[floor(Language())][13]), 9, 7
                )
            else:
                graphics.drawString("HINT:_Double_click_the_weapon_to_equip_it.", 9, 7)
        elif this._texthint == 6:
            if Language() >= 0:
                graphics.drawString(
                    str(CustomLists.RandostuffLANG[floor(Language())][14]), 9, 7
                )
            else:
                graphics.drawString("WARNING:_Some_people_play_for_years._The_wife_leaves_them,_the_children_cry_for_help,_but_there_is_no_answer..._only_more_IdleOn...", 9, 7)
```

**Uses:** `LANGUAGEfont`, `Language`, `PlayerHPmax`, `drawString`, `setFont`  
**Reads:** `CustomLists`, `PlayerHP`  

### _event_Updating

**Inputs:** `e`

**Tables:** `RandostuffLANG[*][37]`, `RandostuffLANG[*][38]`, `RandostuffLANG[*][39]`, `RandostuffLANG[*][40]`, `RandostuffLANG[*][41]`, `RandostuffLANG[*][42]`, `RandostuffLANG[*][43]`, `RandostuffLANG[*][44]`

```python
UserInfo_entry = str(save.UserInfo[0])
if this.wrapper.enabled:
    if len(this._DialogueBoxActors) != 0:
        e = this._DialogueBoxActors[0]
        s = this._DialogueBoxCoord[0]
        r = save.OtherPlayers
        e.setX(
            s
            + (r[UserInfo_entry].getX() - this._DialogueBoxCoord[2])
        )
        e = this._DialogueBoxActors[0]
        s = this._DialogueBoxCoord[1]
        r = save.OtherPlayers
        e.setY(
            s
            + (r[UserInfo_entry].getY() - this._DialogueBoxCoord[3])
        )
    if this._DummyDistanceBEST == 0:
        r = save.OtherPlayers
        e = "2a" == r[UserInfo_entry].getAnimation()
    else:
        e = false
    if e:
        this._DummyDistanceBEST = 1
        runLater(3000, null) given e:
            if len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
            if "EquipmentWeapons2" != save.EquipmentOrder[0][1]:
                if Language() >= 0:
                    n = str(CustomLists.RandostuffLANG[floor(Language())][37])
                    e = save.OtherPlayers
                    r = e[UserInfo_entry].getX() - 67
                    e = save.OtherPlayers
                    e = DialogueETC(
                        "Epic_Gamer", n, r,
                        e[UserInfo_entry].getY() - 20
                    )
                    this._DummyTexto = str(e)
                else:
                    e = save.OtherPlayers
                    n = e[UserInfo_entry].getX() - 67
                    e = save.OtherPlayers
                    r = DialogueETC(
                        "Epic_Gamer", "They're_too_tough,_we_need_a_better_weapon!_Let's_check_out_that_conveniently_placed_ANVIL!", n,
                        e[UserInfo_entry].getY() - 20
                    )
                    this._DummyTexto = str(r)
            else:
                e = save.OtherPlayers
                n = e[UserInfo_entry].getX() - 67
                e = save.OtherPlayers
                r = DialogueETC(
                    "Epic_Gamer", "Woah!_You_did_all_that_without_me..._saying_anything..._thats_strange.", n,
                    e[UserInfo_entry].getY() - 20
                )
                this._DummyTexto = str(r)
            runLater(3000, null):
                this._textfade = 0
                n = this.attributeTweens._textfade
                if null == n:
                    (n = new TweenFloat()).doOnUpdate():
                        this._textfade = n.value
                    this.attributeTweens._textfade = n
                n.tween(this._textfade, 100, Easing.linear, 1100)
                this._texthint = 1
            this._DialogueBoxActors = []
            this._DialogueBoxActors.push(getLastCreatedActor())
            this._DialogueBoxCoord = []
            this._DialogueBoxCoord.push(getLastCreatedActor().getX())
            this._DialogueBoxCoord.push(getLastCreatedActor().getY())
            n = this._DialogueBoxCoord
            e = save.OtherPlayers
            n.push(e[UserInfo_entry].getX())
            n = this._DialogueBoxCoord
            e = save.OtherPlayers
            n.push(e[UserInfo_entry].getY())
        runLater(8000, null):
            if this._DummyDistanceBEST == 1 and len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
    if this._DummyDistanceBEST == 2 and save.MenuType == 0:
        this._DummyDistanceBEST = 3
        runLater(100, null) given e:
            if len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
            if Language() >= 0:
                n = str(CustomLists.RandostuffLANG[floor(Language())][38])
                e = save.OtherPlayers
                r = e[UserInfo_entry].getX() - 67
                e = save.OtherPlayers
                e = DialogueETC(
                    "Epic_Gamer", n, r,
                    e[UserInfo_entry].getY() - 20
                )
                this._DummyTexto = str(e)
            else:
                e = save.OtherPlayers
                n = e[UserInfo_entry].getX() - 67
                e = save.OtherPlayers
                r = DialogueETC(
                    "Epic_Gamer", "I_need_some_Ores_and_Logs_to_craft_that_weapon._Tap_on_those_glowing_rocks!", n,
                    e[UserInfo_entry].getY() - 20
                )
                this._DummyTexto = str(r)
            runLater(1500, null):
                n = this.attributeTweens._textfade
                if null == n:
                    (n = new TweenFloat()).doOnUpdate():
                        this._textfade = n.value
                    this.attributeTweens._textfade = n
                n.tween(this._textfade, 0, Easing.linear, 350)
            runLater(3100, null):
                this._textfade = 0
                n = this.attributeTweens._textfade
                if null == n:
                    (n = new TweenFloat()).doOnUpdate():
                        this._textfade = n.value
                    this.attributeTweens._textfade = n
                n.tween(this._textfade, 100, Easing.linear, 1100)
                this._texthint = 2
            this._DialogueBoxActors = []
            this._DialogueBoxActors.push(getLastCreatedActor())
            this._DialogueBoxCoord = []
            this._DialogueBoxCoord.push(getLastCreatedActor().getX())
            this._DialogueBoxCoord.push(getLastCreatedActor().getY())
            n = this._DialogueBoxCoord
            e = save.OtherPlayers
            n.push(e[UserInfo_entry].getX())
            n = this._DialogueBoxCoord
            e = save.OtherPlayers
            n.push(e[UserInfo_entry].getY())
        runLater(8500, null):
            if this._DummyDistanceBEST == 3 and len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
    if this._DummyDistanceBEST == 3:
        r = save.OtherPlayers
        e = "5" == r[UserInfo_entry].getAnimation()
    else:
        e = false
    if e:
        this._DummyDistanceBEST = 4
        runLater(3000, null) given e:
            if len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
            if Language() >= 0:
                t = str(CustomLists.RandostuffLANG[floor(Language())][39])
                e = save.OtherPlayers
                s = e[UserInfo_entry].getX() - 67
                e = save.OtherPlayers
                e = DialogueETC(
                    "Epic_Gamer", t, s,
                    e[UserInfo_entry].getY() - 20
                )
                this._DummyTexto = str(e)
            else:
                e = save.OtherPlayers
                t = e[UserInfo_entry].getX() - 67
                e = save.OtherPlayers
                s = DialogueETC(
                    "Epic_Gamer", "Drag_over_the_ores_to_pick_them_up!", t,
                    e[UserInfo_entry].getY() - 20
                )
                this._DummyTexto = str(s)
            this._DialogueBoxActors = []
            this._DialogueBoxActors.push(getLastCreatedActor())
            this._DialogueBoxCoord = []
            this._DialogueBoxCoord.push(getLastCreatedActor().getX())
            this._DialogueBoxCoord.push(getLastCreatedActor().getY())
            t = this._DialogueBoxCoord
            e = save.OtherPlayers
            t.push(e[UserInfo_entry].getX())
            t = this._DialogueBoxCoord
            e = save.OtherPlayers
            t.push(e[UserInfo_entry].getY())
        runLater(5000, null):
            if this._DummyDistanceBEST == 4 and len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
    if this._DummyDistanceBEST == 4
        and save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.Starlight > 3:
        if len(this._DialogueBoxActors) != 0:
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
        this._DummyDistanceBEST = 5
        if Language() >= 0:
            e = str(CustomLists.RandostuffLANG[floor(Language())][40])
            r = save.OtherPlayers
            s = r[UserInfo_entry].getX() - 67
            r = save.OtherPlayers
            this._DummyTexto = str(DialogueETC("Epic_Gamer", e, s, r[UserInfo_entry].getY()
              - 20))
        else:
            r = save.OtherPlayers
            e = r[UserInfo_entry].getX() - 67
            r = save.OtherPlayers
            this._DummyTexto = str(DialogueETC("Epic_Gamer", "We_still_need_Logs,_tap_on_that_glowing_tree_on_the_right!", e, r[UserInfo_entry].getY()
              - 20))
        runLater(1000, null):
            n = this.attributeTweens._textfade
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._textfade = n.value
                this.attributeTweens._textfade = n
            n.tween(this._textfade, 0, Easing.linear, 350)
        runLater(2000, null):
            this._textfade = 0
            n = this.attributeTweens._textfade
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._textfade = n.value
                this.attributeTweens._textfade = n
            n.tween(this._textfade, 100, Easing.linear, 1100)
            this._texthint = 3
        this._DialogueBoxActors = []
        this._DialogueBoxActors.push(getLastCreatedActor())
        this._DialogueBoxCoord = []
        this._DialogueBoxCoord.push(getLastCreatedActor().getX())
        this._DialogueBoxCoord.push(getLastCreatedActor().getY())
        e = this._DialogueBoxCoord
        r = save.OtherPlayers
        e.push(r[UserInfo_entry].getX())
        e = this._DialogueBoxCoord
        r = save.OtherPlayers
        e.push(r[UserInfo_entry].getY())
        runLater(7000, null):
            if this._DummyDistanceBEST == 5 and len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
    if this._DummyDistanceBEST == 5:
        r = save.OtherPlayers
        e = "6" == r[UserInfo_entry].getAnimation()
    else:
        e = false
    if e:
        this._DummyDistanceBEST = 6
        runLater(2000, null) given e:
            if len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
            if Language() >= 0:
                t = str(CustomLists.RandostuffLANG[floor(Language())][41])
                e = save.OtherPlayers
                s = e[UserInfo_entry].getX() - 67
                e = save.OtherPlayers
                e = DialogueETC(
                    "Epic_Gamer", t, s,
                    e[UserInfo_entry].getY() - 20
                )
                this._DummyTexto = str(e)
            else:
                e = save.OtherPlayers
                t = e[UserInfo_entry].getX() - 67
                e = save.OtherPlayers
                s = DialogueETC(
                    "Epic_Gamer", "Hey_thanks_for_helping_me_through_this_tutorial_btw_#", t,
                    e[UserInfo_entry].getY() - 20
                )
                this._DummyTexto = str(s)
            this._DialogueBoxActors = []
            this._DialogueBoxActors.push(getLastCreatedActor())
            this._DialogueBoxCoord = []
            this._DialogueBoxCoord.push(getLastCreatedActor().getX())
            this._DialogueBoxCoord.push(getLastCreatedActor().getY())
            t = this._DialogueBoxCoord
            e = save.OtherPlayers
            t.push(e[UserInfo_entry].getX())
            t = this._DialogueBoxCoord
            e = save.OtherPlayers
            t.push(e[UserInfo_entry].getY())
        runLater(14000, null):
            if this._DummyDistanceBEST == 6 and len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
    if this._DummyDistanceBEST == 6
        and save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.AlienTreetutorial > 3:
        this._DummyDistanceBEST = 7
        if len(this._DialogueBoxActors) != 0:
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
        if Language() >= 0:
            e = str(CustomLists.RandostuffLANG[floor(Language())][42])
            r = save.OtherPlayers
            s = r[UserInfo_entry].getX() - 67
            r = save.OtherPlayers
            this._DummyTexto = str(DialogueETC("Epic_Gamer", e, s, r[UserInfo_entry].getY()
              - 20))
        else:
            r = save.OtherPlayers
            e = r[UserInfo_entry].getX() - 67
            r = save.OtherPlayers
            this._DummyTexto = str(DialogueETC("Epic_Gamer", "That's_all_the_materials_we_need,_time_to_craft!", e, r[UserInfo_entry].getY()
              - 20))
        runLater(1000, null):
            n = this.attributeTweens._textfade
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._textfade = n.value
                this.attributeTweens._textfade = n
            n.tween(this._textfade, 0, Easing.linear, 350)
        runLater(2000, null):
            this._textfade = 0
            n = this.attributeTweens._textfade
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._textfade = n.value
                this.attributeTweens._textfade = n
            n.tween(this._textfade, 100, Easing.linear, 1100)
            this._texthint = 4
        this._DialogueBoxActors = []
        this._DialogueBoxActors.push(getLastCreatedActor())
        this._DialogueBoxCoord = []
        this._DialogueBoxCoord.push(getLastCreatedActor().getX())
        this._DialogueBoxCoord.push(getLastCreatedActor().getY())
        e = this._DialogueBoxCoord
        r = save.OtherPlayers
        e.push(r[UserInfo_entry].getX())
        e = this._DialogueBoxCoord
        r = save.OtherPlayers
        e.push(r[UserInfo_entry].getY())
        runLater(8000, null):
            if this._DummyDistanceBEST == 7 and len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
    if this._DummyDistanceBEST == 7
        and save.PixelHelperActor[0].ActorEvents_29._ItemsOwnedMap.EquipmentWeapons2 > 0:
        this._DummyDistanceBEST = 8
        if len(this._DialogueBoxActors) != 0:
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
        if Language() >= 0:
            e = str(CustomLists.RandostuffLANG[floor(Language())][43])
            r = save.OtherPlayers
            s = r[UserInfo_entry].getX() - 67
            r = save.OtherPlayers
            this._DummyTexto = str(DialogueETC("Epic_Gamer", e, s, r[UserInfo_entry].getY()
              - 20))
        else:
            r = save.OtherPlayers
            e = r[UserInfo_entry].getX() - 67
            r = save.OtherPlayers
            this._DummyTexto = str(DialogueETC("Epic_Gamer", "Tap_the_'Items'_button,_and_double_click_that_new_weapon_to_equip_it!", e, r[UserInfo_entry].getY()
              - 20))
        runLater(1500, null):
            n = this.attributeTweens._textfade
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._textfade = n.value
                this.attributeTweens._textfade = n
            n.tween(this._textfade, 0, Easing.linear, 350)
        runLater(3000, null):
            this._textfade = 0
            n = this.attributeTweens._textfade
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._textfade = n.value
                this.attributeTweens._textfade = n
            n.tween(this._textfade, 100, Easing.linear, 1100)
            this._texthint = 5
        this._DialogueBoxActors = []
        this._DialogueBoxActors.push(getLastCreatedActor())
        this._DialogueBoxCoord = []
        this._DialogueBoxCoord.push(getLastCreatedActor().getX())
        this._DialogueBoxCoord.push(getLastCreatedActor().getY())
        e = this._DialogueBoxCoord
        r = save.OtherPlayers
        e.push(r[UserInfo_entry].getX())
        e = this._DialogueBoxCoord
        r = save.OtherPlayers
        e.push(r[UserInfo_entry].getY())
    if this._DummyDistanceBEST == 8
        and "EquipmentWeapons2" == save.EquipmentOrder[0][1]:
        this._DummyDistanceBEST = 9
        if len(this._DialogueBoxActors) != 0:
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
        if Language() >= 0:
            e = str(CustomLists.RandostuffLANG[floor(Language())][44])
            r = save.OtherPlayers
            s = r[UserInfo_entry].getX() - 67
            r = save.OtherPlayers
            this._DummyTexto = str(DialogueETC("Epic_Gamer", e, s, r[UserInfo_entry].getY()
              - 20))
        else:
            r = save.OtherPlayers
            e = r[UserInfo_entry].getX() - 67
            r = save.OtherPlayers
            this._DummyTexto = str(DialogueETC("Epic_Gamer", "LETS_SLAY_SOME_DEMONS_\\", e, r[UserInfo_entry].getY()
              - 20))
        runLater(1500, null):
            n = this.attributeTweens._textfade
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._textfade = n.value
                this.attributeTweens._textfade = n
            n.tween(this._textfade, 0, Easing.linear, 350)
        runLater(2000, null):
            this._textfade = 0
            n = this.attributeTweens._textfade
            if null == n:
                (n = new TweenFloat()).doOnUpdate():
                    this._textfade = n.value
                this.attributeTweens._textfade = n
            n.tween(this._textfade, 100, Easing.linear, 1100)
            this._texthint = 6
        this._DialogueBoxActors = []
        this._DialogueBoxActors.push(getLastCreatedActor())
        this._DialogueBoxCoord = []
        this._DialogueBoxCoord.push(getLastCreatedActor().getX())
        this._DialogueBoxCoord.push(getLastCreatedActor().getY())
        e = this._DialogueBoxCoord
        r = save.OtherPlayers
        e.push(r[UserInfo_entry].getX())
        e = this._DialogueBoxCoord
        r = save.OtherPlayers
        e.push(r[UserInfo_entry].getY())
        runLater(7000, null):
            if this._DummyDistanceBEST == 9 and len(this._DialogueBoxActors) != 0:
                recycleActor(this._DialogueBoxActors[0])
                this._DialogueBoxActors = []
```

**Uses:** `DialogueETC`, `Language`, `doOnUpdate`, `getAnimation`, `getX`, `getY`, `push`, `setX`, `setY`, `tween`  
**Reads:** `CustomLists`, `EquipmentOrder`, `MenuType`, `OtherPlayers`, `PixelHelperActor`, `UserInfo`  

### init

**Tables:** `RandostuffLANG[*][45]`

```python
UserInfo_entry = str(save.UserInfo[0])
this._clickz = 0
this._texthint = 0
this._textfade = 0
this._DummyDistanceBEST = 0
save.AFKtarget = "Nothing"
if save.OptionsList[1] == 1:
    this._DummyDistanceBEST = 2134
runLater(8000, null):
    pass
this._ImgInstKeyboard = []
this._ImgInstKeyboard.push(0)
this._ImgInstKeyboard.push(0)
this._ImgInstKeyboard.push(0)
this._ImgInstKeyboard.push(0)
this._ImgInstKeyboard.push(0)
this._Flashings = 0
save.OptionsList[1] = 1
this._DialogueBoxActors = []
getActor(3).setAnimation("Anvil")
getActor(3).growTo(2, 2, 0.01, Easing.linear)
save.Platforms[0] = 0
save.Platforms[1] = 19
getActor(2).setX(0)
getActor(2).setY(155)
getActor(1).setY(-150)
save.DummyText = "TrueOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
save.DummyText = "CameraOrigin"
createRecycledActor(
    getActorType(69), 0, 0, 0
)
getLastCreatedActor().makeAlwaysSimulate()
save.SceneEvents_n = "SceneEvents_21"
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
this._LastMap = save.CurrentMap
save.CurrentMap = 21
save.DummyNumber = ArbitraryCode("LevelReqPortals")
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemiesTEMP", 0
)
setValueForScene(
    save.SceneEvents_n, "_NumberOfEnemies", 0
)
r = floor(save.CurrentMap)
for i in range(r): # walks save.MonstersOnScreen[0..r - 1]
    setValueForScene(
        save.SceneEvents_n, "_NumberOfEnemies",
        getValueForScene(
            save.SceneEvents_n, "_NumberOfEnemies"
        )
        + save.MonstersOnScreen[i]
    )
setValueForScene(
    save.SceneEvents_n, "_DefaultExpType", 0
)
this._NumberOfNodes = 4
setValueForScene(
    save.SceneEvents_n, "_NumberOfNodes", this._NumberOfNodes
)
save.ItemGetPixelQueue = []
save.MenuType2TabSelected = 0
save.MenuType2 = 0
setValueForScene(
    save.SceneEvents_n, "_PortalsXY", []
)
this._dummyList = []
this._dummyList.push(18)
this._dummyList.push(211)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
this._dummyList = []
this._dummyList.push(905)
this._dummyList.push(319)
getValueForScene(save.SceneEvents_n, "_PortalsXY").push(this._dummyList)
createRecycledActor(
    getActorType(29), 0, 0, 0
)
setValueForScene(
    save.SceneEvents_n, "_MonsterHPtotal",
    save.PixelHelperActor[0].ActorEvents_29._MonsterHPtotal
)
this._HeightofMonster = save.PixelHelperActor[0].ActorEvents_29._HeightofMonster
save.MapMonstersList = []
save.MonsterHP = []
save.Player = []
save.NodeNeighbors = []
save.MonsterAlive = []
save.MonsterWillDie = []
save.DamagePixels = []
this._IdlePlatforms = []
this._IdlePlatforms.push(999)
setValueForScene(
    save.SceneEvents_n, "_IdlePlatforms", this._IdlePlatforms
)
this._dummyList = []
this._dummyList.push(3)
this._dummyList.push(6)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(2)
this._dummyList.push(4)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(2)
this._dummyList.push(5)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(3)
save.NodeNeighbors.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighbors.push(this._dummyList)
save.NodeNeighborType = []
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(3)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(1)
this._dummyList.push(0)
this._dummyList.push(2)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborType.push(this._dummyList)
s = []
i = Engine.engine
save.NodeNeighborConnectorX = s
this._dummyList = []
this._dummyList.push(513)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(513)
this._dummyList.push(0)
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
this._dummyList = []
this._dummyList.push(0)
save.NodeNeighborConnectorX.push(this._dummyList)
save.NodeX[0] = 169
save.NodeX[1] = 0
save.NodeX[2] = 85
save.NodeX[3] = 213
save.NodeX[4] = 30
save.NodeX[5] = 927
save.NodeX[6] = 466
save.NodeLength[0] = 851
save.NodeLength[1] = 109
save.NodeLength[2] = 206
save.NodeLength[3] = 942
save.NodeLength[4] = 30
save.NodeLength[5] = 955
save.NodeLength[6] = 466
save.NodeY[0] = 179
save.NodeY[1] = 286
save.NodeY[2] = 338
save.NodeY[3] = 391
save.NodeY[4] = 288
save.NodeY[5] = 396
save.NodeY[6] = 179
this._MonsterAlive = []
save.MonsterWillDie.push(0)
save.MonsterAlive.push(1)
for i in range(8): # walks save.MonsterAlive[1..8]
    save.dummyMonsterID = i + 1
    save.MonsterWillDie.push(0)
    save.MonsterAlive.push(1)
    save.DummyNumber = 0
    if i < 6 and i > 0:
        save.dummyMonsterTYPE = "demonPtutorial"
        save.dummyMonsterNODE = 3
        r = getActorType(1)
        temp = randomInt(
            floor(save.NodeX[floor(save.dummyMonsterNODE)]),
            floor(save.NodeLength[floor(save.dummyMonsterNODE)])
        )
        o = save.NodeY[floor(save.dummyMonsterNODE)]
        u = MonsterDefinitions.get()
        u = o - u[save.dummyMonsterTYPE].HeightOfMonster
        g = MonsterDefinitions.get()
        createRecycledActor(
            r, temp, u
            + (g[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2, 0
        )
    elif i < 7:
        save.dummyMonsterTYPE = "Starlight"
        save.dummyMonsterNODE = 0
        createRecycledActor(
            getActorType(1), 215,
            save.NodeY[floor(save.dummyMonsterNODE)] - 40, 0
        )
    else:
        save.dummyMonsterTYPE = "AlienTreetutorial"
        save.dummyMonsterNODE = 0
        r = getActorType(1)
        temp = save.NodeY[floor(save.dummyMonsterNODE)] - 100
        u = MonsterDefinitions.get()
        createRecycledActor(
            r, 708, temp
            + (u[save.dummyMonsterTYPE].HeightOfMonster - 50) / 2, 0
        )
    save.MapMonstersList.push(getLastCreatedActor())
    r = save.MonsterHP
    temp = MonsterDefinitions.get()
    r[i + 1] = temp[save.dummyMonsterTYPE].MonsterHPTotal
    save.MonsterAlive[i + 1] = 0
    if save.MonsterRespawnTime[floor(i + (1 + getValueForScene(save.SceneEvents_n, "_NumberOfEnemies")))] <= 0:
        save.MonsterAlive[i + 1] = 1
save.DummyNumber = ArbitraryCode("PlayerMoveMapsYOU")
save.DummyNumber = ArbitraryCode("MakeNewPlayerMap")
if this._LastMap == 20:
    save.dummyMonsterNODE = 1
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[0][0]
else:
    save.dummyMonsterNODE = 3
    save.OptionsList[6] = getValueForScene(save.SceneEvents_n, "_PortalsXY")[1][0]
save.OptionsList[6] -= 24
u = save.PlayerMoveMaps[2]
g = UserInfo_entry
u[g] = save.dummyMonsterNODE
save.DummyText = UserInfo_entry
createRecycledActor(
    getActorType(20),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
setValueForScene(
    save.SceneEvents_n, "_MouseClickX",
    save.OptionsList[6] + 35
)
save.Player.push(getLastCreatedActor())
u = save.OtherPlayers
g = UserInfo_entry
u[g] = getLastCreatedActor()
createRecycledActor(
    getActorType(31),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
createRecycledActor(
    getActorType(24),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 1
)
save.dummyActor = []
save.dummyActor.push(-1)
save.dummyActor.push(0)
save.dummyActor.push(0)
createRecycledActor(
    getActorType(47), 18, 211, 2
)
s = []
save.dummyActor = s
save.dummyActor.push(0)
save.dummyActor.push(1)
save.dummyActor.push(save.KillsLeft2Advance[floor(save.CurrentMap)][floor(save.dummyActor[0])])
createRecycledActor(
    getActorType(47), 905, 319, 2
)
getActor(2).sendToBack()
getActor(1).sendToBack()
this._DialogueBoxActors = []
if this._DummyDistanceBEST == 0:
    runLater(600, null) given t:
        if Language() >= 0:
            i = str(CustomLists.RandostuffLANG[floor(Language())][45])
            t = save.OtherPlayers
            s = t[UserInfo_entry].getX() - 5
            t = save.OtherPlayers
            t = DialogueETC(
                "Epic_Gamer", i, s,
                t[UserInfo_entry].getY() - 20
            )
            this._DummyTexto = str(t)
        else:
            t = save.OtherPlayers
            i = t[UserInfo_entry].getX() - -5
            t = save.OtherPlayers
            s = DialogueETC(
                "Epic_Gamer", "Huh..._thats_weird,_who_would_put_an_Anvil_all_the_way_out_here?", i,
                t[UserInfo_entry].getY() - 20
            )
            this._DummyTexto = str(s)
        this._DialogueBoxActors = []
        this._DialogueBoxActors.push(getLastCreatedActor())
        this._DialogueBoxCoord = []
        this._DialogueBoxCoord.push(getLastCreatedActor().getX())
        this._DialogueBoxCoord.push(getLastCreatedActor().getY())
        i = this._DialogueBoxCoord
        t = save.OtherPlayers
        i.push(t[UserInfo_entry].getX())
        i = this._DialogueBoxCoord
        t = save.OtherPlayers
        i.push(t[UserInfo_entry].getY())
    runLater(5000, null):
        if this._DummyDistanceBEST == 0 and len(this._DialogueBoxActors) != 0:
            recycleActor(this._DialogueBoxActors[0])
            this._DialogueBoxActors = []
this.addListener(
    Script.engine.whenDrawing,
    v(this, this._event_Drawing)
)
this.addListener(
    Script.engine.whenAnyKeyReleased,
    v(this, this._event_AnyKey)
)
runPeriodically(
    750,
    v(this, this._event_EveryNsecs), null
)
this.addListener(
    getRegion(1).whenMousedOver,
    v(this, this._event_Portal1)
)
this.addListener(
    getRegion(0).whenMousedOver,
    v(this, this._event_Portal0)
)
this.addListener(
    getRegion(2).whenMousedOver,
    v(this, this._event_Anvil)
)
this.addListener(
    Script.engine.whenMouseReleased,
    v(this, this._event_Click)
)
this.addListener(
    Script.engine.whenUpdated,
    v(this, this._event_Updating)
)
```

**Uses:** `ArbitraryCode`, `DialogueETC`, `Language`, `addListener`, `getX`, `getY`, `growTo`, `makeAlwaysSimulate`, `push`, `sendToBack`, `setAnimation`, `setX`, `setY`, `v`  
**Reads:** `AFKtarget`, `CurrentMap`, `CustomLists`, `DamagePixels`, `DummyNumber`, `DummyText`, `ItemGetPixelQueue`, `KillsLeft2Advance`, `MapMonstersList`, `MenuType2`, `MenuType2TabSelected`, `MonsterAlive`, `MonsterHP`, `MonsterRespawnTime`, `MonsterWillDie`, `MonstersOnScreen`, `NodeLength`, `NodeNeighborConnectorX`, `NodeNeighborType`, `NodeNeighbors`, `NodeX`, `NodeY`, `OptionsList`, `OtherPlayers`, `PixelHelperActor`, `Platforms`, `Player`, `PlayerMoveMaps`, `SceneEvents_n`, `UserInfo`, `dummyActor`, `dummyMonsterID`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
