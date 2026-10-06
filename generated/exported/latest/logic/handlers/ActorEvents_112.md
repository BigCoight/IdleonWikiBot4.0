# ActorEvents_112

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Click](#_event_click)

---

### _event_Click

**Tables:** `SceneNPCnodes[*]`, `SceneTransitions[*]`, `SceneTransitions[*][*][0]`

```python
if this.wrapper.enabled:
    runLater(20, this.actor) given t:
        if save.PortalSelectedArrow != 2 and "Arrow" == this._Type:
            i = save.PlayerMoveMaps[2]
            n = str(save.UserInfo[0])
            save.PlayerDestination = i[n]
            for n in range(len(CustomLists.SceneTransitions[floor(save.CurrentMap)])):
                if save.PlayerDestination == CustomLists.SceneTransitions[floor(save.CurrentMap)][n][0]:
                    save.PixelHelperActor[10].setX(getValueForScene(save.SceneEvents_n, "_PortalsXY")[n][0]
                      + 8)
                    save.PixelHelperActor[10].setY(getValueForScene(save.SceneEvents_n, "_PortalsXY")[n][1]
                      - 15)
                    this._HiddenStatus = 0
                    this.actor.enableActorDrawing()
                    save.PortalSelectedArrow = 1
                    break
                if n + 1 == len(CustomLists.SceneTransitions[floor(save.CurrentMap)]):
                    if save.PlayerDestination not in CustomLists.SceneNPCnodes[floor(save.CurrentMap)]:
                        save.PortalSelectedArrow = -1
```

**Uses:** `enableActorDrawing`, `setX`, `setY`  
**Reads:** `CurrentMap`, `CustomLists`, `PixelHelperActor`, `PlayerDestination`, `PlayerMoveMaps`, `PortalSelectedArrow`, `SceneEvents_n`, `UserInfo`  
