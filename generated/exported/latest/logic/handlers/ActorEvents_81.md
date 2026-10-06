# ActorEvents_81

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `DungPlatforms[*][4]`, `IslandPlatformsInfo[*][4]`, `RANDOlist[93]`, `RANDOlist[93][*]`, `RiftStuff[6][*]`, `TournyStuff[42][*]`

```python
this.actor.makeAlwaysSimulate()
this._YinitialBG = this.actor.getY()
this._AllMapsForAnimationX = []
this._DummyList = []
this._DummyList.push(6)
this._DummyList.push(7)
this._DummyList.push(10)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(8)
this._DummyList.push(9)
this._DummyList.push(15)
this._DummyList.push(38)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(11)
this._DummyList.push(12)
this._DummyList.push(32)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(212)
this._DummyList.push(213)
this._DummyList.push("temp")
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(13)
this._DummyList.push(18)
this._DummyList.push(30)
this._DummyList.push("temp")
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(3)
this._DummyList.push(16)
this._DummyList.push(19)
this._DummyList.push(24)
this._DummyList.push(25)
this._DummyList.push(37)
this._DummyList.push(40)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(0)
this._DummyList.push(1)
this._DummyList.push(2)
this._DummyList.push(14)
this._DummyList.push(17)
this._DummyList.push(36)
this._DummyList.push(31)
this._DummyList.push(39)
this._DummyList.push(42)
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(-1)
this._DummyList.push("temp")
this._DummyList.push("temp")
this._DummyList.push("temp")
this._DummyList.push(105)
this._DummyList.push(106)
this._DummyList.push(107)
this._DummyList.push(108)
this._DummyList.push(109)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(20)
this._DummyList.push(21)
this._DummyList.push(22)
this._DummyList.push(150)
this._DummyList.push(151)
this._DummyList.push(152)
this._DummyList.push(153)
this._DummyList.push(154)
this._DummyList.push(164)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(50)
this._DummyList.push(51)
this._DummyList.push(52)
this._DummyList.push(53)
this._DummyList.push(68)
this._DummyList.push(71)
this._DummyList.push(73)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(26)
this._DummyList.push(27)
this._DummyList.push(28)
this._DummyList.push(29)
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(62)
this._DummyList.push(63)
this._DummyList.push(64)
this._DummyList.push(65)
this._DummyList.push(66)
this._DummyList.push(69)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push("temp")
this._DummyList.push("temp")
this._DummyList.push("temp")
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(54)
this._DummyList.push(55)
this._DummyList.push("temp")
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(57)
this._DummyList.push(58)
this._DummyList.push(59)
this._DummyList.push(60)
this._DummyList.push("temp")
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push("temp")
this._DummyList.push("temp")
this._DummyList.push("temp")
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(100)
this._DummyList.push(101)
this._DummyList.push(103)
this._DummyList.push(104)
this._DummyList.push(115)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(116)
this._DummyList.push(117)
this._DummyList.push(120)
this._DummyList.push("temp")
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(114)
this._DummyList.push(110)
this._DummyList.push(111)
this._DummyList.push(112)
this._DummyList.push(113)
this._DummyList.push(118)
this._DummyList.push(119)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(102)
this._DummyList.push("temp")
this._DummyList.push("temp")
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push("temp")
this._DummyList.push("temp")
this._DummyList.push("temp")
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(155)
this._DummyList.push(156)
this._DummyList.push(157)
this._DummyList.push(158)
this._DummyList.push(159)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(160)
this._DummyList.push(161)
this._DummyList.push(162)
this._DummyList.push(163)
this._DummyList.push(165)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(61)
this._DummyList.push("temp")
this._DummyList.push("temp")
this._DummyList.push("temp")
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(200)
this._DummyList.push(201)
this._DummyList.push(202)
this._DummyList.push(203)
this._DummyList.push(204)
this._DummyList.push(205)
this._DummyList.push(215)
this._DummyList.push(216)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(206)
this._DummyList.push(207)
this._DummyList.push(208)
this._DummyList.push(209)
this._DummyList.push(210)
this._DummyList.push(211)
this._DummyList.push(214)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(166)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(250)
this._DummyList.push(251)
this._DummyList.push(252)
this._DummyList.push(253)
this._DummyList.push(254)
this._DummyList.push(255)
this._DummyList.push(265)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(256)
this._DummyList.push(257)
this._DummyList.push(258)
this._DummyList.push(259)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(262)
this._DummyList.push(263)
this._DummyList.push(264)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(260)
this._DummyList.push(261)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(266)
this._DummyList.push(999)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(300)
this._DummyList.push(301)
this._DummyList.push(302)
this._DummyList.push(303)
this._DummyList.push(304)
this._DummyList.push(305)
this._DummyList.push(306)
this._DummyList.push(307)
this._DummyList.push(308)
this._DummyList.push(309)
this._DummyList.push(310)
this._DummyList.push(311)
this._DummyList.push(312)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(313)
this._DummyList.push(314)
this._DummyList.push(315)
this._DummyList.push(316)
this._DummyList.push(317)
this._DummyList.push(318)
this._DummyList.push(319)
this._DummyList.push(320)
this._DummyList.push(321)
this._DummyList.push(322)
this._DummyList.push(323)
this._DummyList.push(324)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(325)
this._DummyList.push(326)
this._AllMapsForAnimationX.push(this._DummyList)
this._DummyList = []
this._DummyList.push(43)
this._AllMapsForAnimationX.push(this._DummyList)
this._AllMapsForAnimationX[floor(CustomLists.TournyStuff[42][floor(save.OptionsListAccount[614])])].push(41)
if save.CurrentMap == 71:
    this._ImgInst = addImgInst(
        str(CustomLists.DungPlatforms[floor(getValueForScene(save.SceneEvents_n, "_RoomID"))][4]).split(",")[5]
          + "bg.png"
    )
    attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
elif save.CurrentMap == 72:
    this._ImgInst = addImgInst(
        str(CustomLists.IslandPlatformsInfo[floor(getValueForScene(save.SceneEvents_n, "_RoomID"))][4]).split(",")[5]
          + "bg.png"
    )
    if save.NONdummies[58] == 5:
        this._ImgInst = addImgInst("Blank.png")
    attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
else:
    for index in range(len(this._AllMapsForAnimationX)):
        if save.CurrentMap in this._AllMapsForAnimationX[index]:
            this._ImgInst = addImgInst(index + "bg.png")
            if save.CurrentMap == 38:
                setFilterForImage(
                    this._ImgInst,
                    createSaturationFilter(0)
                )
            elif save.CurrentMap == 165:
                setFilterForImage(
                    this._ImgInst,
                    createHueFilter(345)
                )
            elif (save.CharacterClass == 4 or save.CharacterClass == 5)
                and GetBuffBonuses(45, 1) > 0:
                for index2 in range(len(CustomLists.RANDOlist[93])):
                    if null != Script.engine.getLayerByName(str(CustomLists.RANDOlist[93][index2]), false):
                        Script.engine.removeLayer(Script.engine.getLayerByName(str(CustomLists.RANDOlist[93][index2])))
                addBackground("des", "gems", 0)
                setFilterForImage(
                    this._ImgInst,
                    createSaturationFilter(20)
                )
            elif save.CharacterClass == 29 and Windwalker("CompassTempest", 0, 0) == 1:
                setFilterForImage(
                    this._ImgInst,
                    createBrightnessFilter(-10)
                )
            elif save.CharacterClass == 40
                and ArcaneType("TesseractArcanist", 0, 0) == 1:
                setFilterForImage(
                    this._ImgInst,
                    createSaturationFilter(140)
                )
            elif save.CurrentMap == 166:
                Rift_value = floor(save.Rift[0] / 5) - 10
                    * floor(floor(save.Rift[0] / 5) / 10)
                if Rift_value == 8:
                    setFilterForImage(
                        this._ImgInst,
                        createSaturationFilter(20)
                    )
                elif CustomLists.RiftStuff[6][Rift_value] != 0:
                    setFilterForImage(
                        this._ImgInst,
                        createHueFilter(CustomLists.RiftStuff[6][Rift_value])
                    )
            elif save.CurrentMap == 212 or save.CurrentMap == 213:
                setFilterForImage(
                    this._ImgInst,
                    createSaturationFilter(60)
                )
            elif save.CurrentMap == 260 or save.CurrentMap == 261:
                this._ImgInst.set_alpha(0.6)
            attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
            break
this.actor.moveToBottom()
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_Updating)
)
```

**Uses:** `ArcaneType`, `GetBuffBonuses`, `Windwalker`, `addImgInst`, `addListener`, `getLayerByName`, `getY`, `makeAlwaysSimulate`, `moveToBottom`, `push`, `removeLayer`, `set_alpha`, `split`, `v`  
**Reads:** `CharacterClass`, `CurrentMap`, `CustomLists`, `NONdummies`, `OptionsListAccount`, `Rift`, `SceneEvents_n`  
