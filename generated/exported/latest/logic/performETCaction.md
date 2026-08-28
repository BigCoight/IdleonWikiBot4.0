# performETCaction

1 rules, rewritten from the game bundle.

[← index](README.md)

## Contents

- [DisableAutoMove](#disableautomove)

---

### DisableAutoMove

```
if (save.PlayerAutoMoveTOGGLE == 1):
    i = str(save.UserInfo[0])
    if save.PlayerMoveMaps[0][i] != 3:
        if save.PlayerMoveMaps[0][str(save.UserInfo[0])] != 4:
            e = save.PlayerMoveMaps[0][str(save.UserInfo[0])] != 6
        else:
            e = false
    else:
        e = false
    if e:
        removeImage(n.__cast(save.PixelHelperActor[0].behaviors.getBehavior("ActorEvents_29"), B)._UIinventory[332])
        n.__cast(save.PixelHelperActor[0].behaviors.getBehavior("ActorEvents_29"), B)._UIinventory[332] = addImgInst("UIbuttons7.png")
        attachImageToActor(
            n.__cast(save.PixelHelperActor[0].behaviors.getBehavior("ActorEvents_29"), B)._UIinventory[332],
            save.PixelHelperActor[0], 413, 480, 1
        )
        i = str(save.UserInfo[0])
        i = str(save.UserInfo[0])
        n.__cast(save.OtherPlayers[i].behaviors.getBehavior("ActorEvents_20"), z)._MouseClickX = save.OtherPlayers[i].getXCenter()
        e = save.OtherPlayers[str(save.UserInfo[0])].getXCenter() - 18
        n.__cast(save.PixelHelperActor[11].behaviors.getBehavior("ActorEvents_112"), fb)._Xcoord = round(e)
        save.PlayerMoveMaps[0][str(save.UserInfo[0])] = 1
        i = str(save.UserInfo[0])
        _ = str(save.UserInfo[0])
        save.PlayerMoveMaps[2][i] = n.__cast(save.OtherPlayers[_].behaviors.getBehavior("ActorEvents_20"), z)._PlayerNode
        Engine.engine.gameAttributes.PlayerAutoMoveTOGGLE = 0
        if n.__cast(save.PixelHelperActor[1].behaviors.getBehavior("ActorEvents_116"), Da)._GeneralINFO[4] == 0:
            n.__cast(save.OtherPlayers[str(save.UserInfo[0])].behaviors.getBehavior("ActorEvents_20"), z)._TargetEnemy = null
```

**Uses:** `__cast`, `addImgInst`, `getBehavior`, `getXCenter`  
**Reads:** `OtherPlayers`, `PixelHelperActor`, `PlayerAutoMoveTOGGLE`, `PlayerMoveMaps`, `UserInfo`  

**Engine residue:** `engine-behavior`, `engine-cast`
