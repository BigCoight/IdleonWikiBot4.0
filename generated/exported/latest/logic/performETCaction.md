# performETCaction

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [DisableAutoMove](#disableautomove)

---

### DisableAutoMove

```
if save.PlayerAutoMoveTOGGLE == 1:
    t = save.PlayerMoveMaps[0]
    i = str(save.UserInfo[0])
    if t[i] != 3:
        t = save.PlayerMoveMaps[0]
        if t[str(save.UserInfo[0])] != 4:
            t = save.PlayerMoveMaps[0]
            e = t[str(save.UserInfo[0])] != 6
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
        e = t[str(save.UserInfo[0])]
        t = save.OtherPlayers
        e.ActorEvents_20._MouseClickX = t[str(save.UserInfo[0])].getXCenter()
        t = save.OtherPlayers
        e = t[str(save.UserInfo[0])].getXCenter() - 18
        save.PixelHelperActor[11].ActorEvents_112._Xcoord = round(e)
        t = save.PlayerMoveMaps[0]
        t[str(save.UserInfo[0])] = 1
        t = save.PlayerMoveMaps[2]
        i = str(save.UserInfo[0])
        temp = str(save.UserInfo[0])
        t[i] = save.OtherPlayers[temp].ActorEvents_20._PlayerNode
        Engine.engine.gameAttributes.PlayerAutoMoveTOGGLE = 0
        if save.PixelHelperActor[1].ActorEvents_116._GeneralINFO[4] == 0:
            t = save.OtherPlayers
            t[str(save.UserInfo[0])].ActorEvents_20._TargetEnemy = null
```

**Uses:** `addImgInst`, `getXCenter`  
**Reads:** `OtherPlayers`, `PixelHelperActor`, `PlayerAutoMoveTOGGLE`, `PlayerMoveMaps`, `UserInfo`  

**Engine residue:** `engine-behavior`
