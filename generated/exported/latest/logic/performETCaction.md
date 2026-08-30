# performETCaction

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [DisableAutoMove](#disableautomove)

---

### DisableAutoMove

```python
UserInfo_entry = str(save.UserInfo[0])
if save.PlayerAutoMoveTOGGLE == 1:
    t = save.PlayerMoveMaps[0]
    i = UserInfo_entry
    if t[i] != 3:
        t = save.PlayerMoveMaps[0]
        if t[UserInfo_entry] != 4:
            t = save.PlayerMoveMaps[0]
            e = t[UserInfo_entry] != 6
        else:
            e = false
    else:
        e = false
    if e:
        removeImage(save.PixelHelperActor[0].ActorEvents_29._UIinventory[332])
        save.PixelHelperActor[0].ActorEvents_29._UIinventory[332] = addImgInst("UIbuttons7.png")
        attachImageToActor(
            save.PixelHelperActor[0].ActorEvents_29._UIinventory[332],
            save.PixelHelperActor[0], 413, 480, 1
        )
        t = save.OtherPlayers
        e = t[UserInfo_entry]
        t = save.OtherPlayers
        e.ActorEvents_20._MouseClickX = t[UserInfo_entry].getXCenter()
        t = save.OtherPlayers
        e = t[UserInfo_entry].getXCenter() - 18
        save.PixelHelperActor[11].ActorEvents_112._Xcoord = round(e)
        t = save.PlayerMoveMaps[0]
        t[UserInfo_entry] = 1
        t = save.PlayerMoveMaps[2]
        i = UserInfo_entry
        temp = UserInfo_entry
        t[i] = save.OtherPlayers[temp].ActorEvents_20._PlayerNode
        Engine.engine.gameAttributes.PlayerAutoMoveTOGGLE = 0
        if save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[4] == 0:
            t = save.OtherPlayers
            t[UserInfo_entry].ActorEvents_20._TargetEnemy = null
```

**Uses:** `addImgInst`, `getXCenter`  
**Reads:** `OtherPlayers`, `PixelHelperActor`, `PlayerAutoMoveTOGGLE`, `PlayerMoveMaps`, `UserInfo`  

**Engine residue:** `engine-behavior`
