# SceneEvents_48

1 handler that read the game's tables, rewritten from the game bundle. They do what the game does when the event fires; they are not rules and compute no answer.

[← index](README.md)

- [_event_Drawing](#_event_drawing)

---

### _event_Drawing

**Inputs:** `graphics`, `t`, `i`

**Tables:** `MapName[*]`

```python
if this.wrapper.enabled:
    graphics.setFont(getFont(106))
    graphics.drawString("4", 12, 3)
    graphics.drawString(".", 27, 10)
    if this._SpikeINFO[2] == 0:
        save.DummyNumber3 = if this._SpikeINFO[6] == 0 then 0 else 8
        graphics.setFont(getFont(33))
        graphics.drawString(
            "GAME_STARTS_IN;",
            round(112 - graphics.font.getTextWidth("GAME_STARTS_IN;")
              / Engine.SCALE / 2), 39
            + save.DummyNumber3
        )
        graphics.setFont(getFont(109))
        if this._SpikeINFO[8] == 1:
            save.DummyNumber = this._SpikeINFO[3]
            save.DummyText = round(floor(save.DummyNumber / 60)
              - 60 * floor(save.DummyNumber / 3600))
              + "min_" + round(round(save.DummyNumber)
              - 60 * floor(save.DummyNumber / 60))
              + "sec"
        else:
            save.DummyText = "Syncing..."
        graphics.drawString(
            save.DummyText,
            round(
                112
                - graphics.font.getTextWidth(save.DummyText) / Engine.SCALE / 2
            ), 55
            + save.DummyNumber3
        )
    else:
        graphics.setFont(getFont(33))
        graphics.drawString(
            "Round;temp" + this._SpikeINFO[1],
            round(112 - graphics.font.getTextWidth("Round;temp" + this._SpikeINFO[1])
              / Engine.SCALE / 2), 39
        )
        if this._SpikeINFO[1] > save.OptionsListAccount[201]:
            save.OptionsListAccount[201] = this._SpikeINFO[1]
        if this._SpikeINFO[3] <= 10:
            graphics.setFont(getFont(248))
            graphics.drawString(
                "NEXT_ROUND:temp" + round(this._SpikeINFO[3]),
                round(480 - graphics.font.getTextWidth("NEXT_ROUND:temp"
                  + round(this._SpikeINFO[3]))
                  / Engine.SCALE / 2), 10
            )
        if this._SpikeINFO[6] == 1:
            graphics.setFont(getFont(108))
            save.DummyText = "REWARDS;" + this._SpikeINFO[7]
            graphics.drawString(
                save.DummyText,
                round(
                    112
                    - graphics.font.getTextWidth(
                        save.DummyText + "="
                    ) / Engine.SCALE / 2
                ), 66
            )
            graphics.drawString(
                "=",
                round(
                    112
                    - graphics.font.getTextWidth(
                        save.DummyText + "="
                    ) / Engine.SCALE / 2
                    + graphics.font.getTextWidth(save.DummyText) / Engine.SCALE
                ), 61
            )
    if abs(this._SpikeINFO[4] - new Date().getTime() / 1000) > 1
        and not isTransitioning():
        t = GameModel.get().scenes
        t = t[getIDForScene(str(CustomLists.MapName[floor(save.PreviousMap)]))].getID()
        n = 0
        i = 0
        s = 0
        if null == s:
            s = 0
        if null == n:
            n = 0
        if null == i:
            i = 0
        s = 0
        n = 0
        i = 0
        if null == n:
            n = 0
        if null == i:
            i = 0
        switchScene(
            t,
            createFadeOut(0.2, i << 16 | n << 8 | s),
            createFadeIn(0.6, i << 16 | n << 8 | s)
        )
    this._SpikeINFO[4] = new Date().getTime() / 1000
    if this._SpikeINFO[6] == 0:
        graphics.setFont(getFont(74))
        graphics.drawString(
            "COME_BACK_TOMORROW!",
            round(112 - graphics.font.getTextWidth("COME_BACK_TOMORROW!")
              / Engine.SCALE / 2), 72
        )
```

**Uses:** `drawString`, `getID`, `getTextWidth`, `getTime`, `setFont`  
**Reads:** `CustomLists`, `DummyNumber`, `DummyNumber3`, `DummyText`, `OptionsListAccount`, `PreviousMap`  
