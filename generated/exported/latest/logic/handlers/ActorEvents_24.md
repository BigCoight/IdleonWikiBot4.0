# ActorEvents_24

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [init](#init)

---

### init

**Tables:** `CompanionDB[*][0]`

```python
this.actor.moveToLayer(Script.engine.getLayerByName("Middlee"))
this.actor.makeAlwaysSimulate()
this._WeaponID = save.DummyText
save.OtherPlayers[this._WeaponID].ActorEvents_20._WeaponActor = this.actor
this._WeaponNAME = str(save.OtherPlayers[this._WeaponID].ActorEvents_20._PlayerEquipmentOrder[0][1])
if this._WeaponID == save.UserInfo[0]:
    this._DummyNumbers = []
    this._DummyNumbers.push(this.actor.getAnimation())
    this._DummyNumbers.push(this.actor.getCurrentFrame())
    this.actor.setAnimation("0")
    e = this.actor
    t = save.ItemDefinitionsGET
    i = str(save.EquipmentOrder[0][1])
    i = t[i].ID
    e.setCurrentFrame(floor(i + CustomMaps.NumberOfWeaponsMAP[str(save.ItemDefinitionsGET[this._WeaponNAME].Type)]))
    save.PlayerImgInst[5] = new BitmapWrapper(new Bitmap(getImageForActor(this.actor)))
    AdjustImgInst(
        "width",
        save.PlayerImgInst[5], 100
    )
    AdjustImgInst(
        "height",
        save.PlayerImgInst[5], 100
    )
    this.actor.setAnimation(str(this._DummyNumbers[0]))
    this.actor.setCurrentFrame(floor(this._DummyNumbers[1]))
    save.PlayerImgInst[9][0] = 0
    save.DummyText = str(save.UserInfo[0])
this.actor.setAnimation("1")
createRecycledActor(
    getActorType(573),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 0
)
createRecycledActor(
    getActorType(683),
    save.OptionsList[6],
    save.NodeY[floor(save.dummyMonsterNODE)] - 49, 0
)
if "Tutorial" not in getCurrentSceneName()
    and "Player" not in getCurrentSceneName()
    and save.CurrentMap != 41:
    save.DummyText3 = "PetByYourSide"
    if this._WeaponID == save.UserInfo[0]:
        if null != FirebaseStorage.getCurrentCompanion():
            save.dummyMonsterTYPE = str(CustomLists.CompanionDB[floor(FirebaseStorage.getCurrentCompanion().split(",")[0])][0])
            createRecycledActor(
                getActorType(1), 0, 0, 0
            )
            save.DummyText3 = "nah"
    elif "" != save.DummyList[2].displayData.P
        and null != save.DummyList[2].displayData.P
        and "null" != str(save.DummyList[2].displayData.P):
        save.dummyMonsterTYPE = str(CustomLists.CompanionDB[floor(str(save.DummyList[2].displayData.P).split(",")[0])][0])
        createRecycledActor(
            getActorType(1), 0, 0, 0
        )
        save.DummyText3 = "nah"
    save.DummyText3 = "nah"
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_FramesAnimations)
)
this.addListener(
    this.actor.whenUpdated,
    v(this, this._event_ImgInst)
)
```

**Uses:** `AdjustImgInst`, `addListener`, `getAnimation`, `getCurrentFrame`, `getLayerByName`, `makeAlwaysSimulate`, `moveToLayer`, `push`, `setAnimation`, `setCurrentFrame`, `split`, `v`  
**Reads:** `CurrentMap`, `CustomLists`, `CustomMaps`, `DummyList`, `DummyText`, `DummyText3`, `EquipmentOrder`, `ItemDefinitionsGET`, `NodeY`, `OptionsList`, `OtherPlayers`, `PlayerImgInst`, `UserInfo`, `dummyMonsterNODE`, `dummyMonsterTYPE`  
