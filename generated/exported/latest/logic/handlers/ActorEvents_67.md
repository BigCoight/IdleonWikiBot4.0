# ActorEvents_67

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `RiftStuff[6][*]`

```python
this.actor.makeAlwaysSimulate()
if save.Platforms[1] == 13 or save.Platforms[1] == 10:
    if "On" == str(eventStatus()):
        this._ImgInst = addImgInst(
            "PlatE"
            + round(save.Platforms[1]) + ".png"
        )
    else:
        this._ImgInst = addImgInst(
            "Plat"
            + round(save.Platforms[1]) + ".png"
        )
elif save.Platforms[1] == 144:
    this._ImgInst = addImgInst(
        "Plat144_"
        + save.OptionsListAccount[614] + ".png"
    )
else:
    this._ImgInst = addImgInst(
        "Plat"
        + round(save.Platforms[1]) + ".png"
    )
if save.CurrentMap == 71:
    clearFiltersForImage(this._ImgInst)
    if getValueForScene(save.SceneEvents_n, "_RoomID") == 2:
        setFilterForImage(
            this._ImgInst,
            createSaturationFilter(51)
        )
    elif getValueForScene(save.SceneEvents_n, "_RoomID") == 3:
        setFilterForImage(
            this._ImgInst,
            createSaturationFilter(50)
        )
        runLater(10, this.actor):
            setFilterForImage(
                this._ImgInst,
                createBrightnessFilter(-38)
            )
    elif getValueForScene(save.SceneEvents_n, "_RoomID") == 4:
        setFilterForImage(
            this._ImgInst,
            createSaturationFilter(30)
        )
        runLater(10, this.actor):
            setFilterForImage(
                this._ImgInst,
                createBrightnessFilter(-38)
            )
    elif getValueForScene(save.SceneEvents_n, "_RoomID") == 17
        or getValueForScene(save.SceneEvents_n, "_RoomID") == 38:
        setFilterForImage(
            this._ImgInst,
            createBrightnessFilter(-30)
        )
    elif getValueForScene(save.SceneEvents_n, "_RoomID") == 41:
        setFilterForImage(
            this._ImgInst,
            createBrightnessFilter(-40)
        )
    elif getValueForScene(save.SceneEvents_n, "_RoomID") == 30:
        setFilterForImage(
            this._ImgInst,
            createBrightnessFilter(-30)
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
elif (save.CharacterClass == 4 or save.CharacterClass == 5)
    and GetBuffBonuses(45, 1) > 0:
    setFilterForImage(
        this._ImgInst,
        createSaturationFilter(20)
    )
elif save.CharacterClass == 29 and Windwalker("CompassTempest", 0, 0) == 1:
    setFilterForImage(
        this._ImgInst,
        createSaturationFilter(125)
    )
elif save.CharacterClass == 40 and ArcaneType("TesseractArcanist", 0, 0) == 1:
    if save.CurrentMap >= 50 and save.CurrentMap < 62:
        setFilterForImage(
            this._ImgInst,
            createSaturationFilter(140)
        )
    else:
        setFilterForImage(
            this._ImgInst,
            createSaturationFilter(175)
        )
attachImageToActor(this._ImgInst, this.actor, 0, 0, 1)
```

**Uses:** `ArcaneType`, `GetBuffBonuses`, `Windwalker`, `addImgInst`, `eventStatus`, `makeAlwaysSimulate`  
**Reads:** `CharacterClass`, `CurrentMap`, `CustomLists`, `OptionsListAccount`, `Platforms`, `Rift`, `SceneEvents_n`  
